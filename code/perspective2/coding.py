"""Step 4: coding. One model, one call per question, multi-label, validated JSON output.

Output per run in <workdir>/coding/<run_id>/: codes_raw.jsonl (every attempt, the replay source),
codes_final.csv (one row per prepared question; exact copies inherit the original's codes) and
manifest.json. Console output: counts only, never questions, domains or rationales.
"""

from __future__ import annotations

import asyncio
import csv
import io
import json
import re
import time
from datetime import date
from pathlib import Path

from . import llm
from .codebook import codebook_for_prompt, load_codebook
from .common import PipelineError, load_dotenv, model_name, resolve, sha256_file, workdir
from .llm import LLMCallError
from .mock import MockCodingClient
from .prepare import load_prepared
from .sample import load_sample_ids

CODED, NO_DOMAIN, NO_KNOWLEDGE, MISSING = "kodiert", "keine_domaene", "keine_wissensfrage", "fehlend"
STATUSES = [CODED, NO_DOMAIN, NO_KNOWLEDGE, MISSING]
KEYS = {"question_id", "domains", "no_knowledge_question", "none_proposal", "rationale"}
MARKERS = ["<!-- RULES:START -->", "<!-- RULES:END -->"]
RETRY_MSG = "Deine Antwort war ungültig: {err}. Antworte ausschließlich mit dem JSON-Objekt."
PLACEHOLDER_RE = re.compile(r"\{\{(CODEBOOK_JSON|CONTEXT|QUESTION_ID|QUESTION)\}\}")
CSV_COLUMNS = ["question_id", "session_id", "is_validation", "status", "domains", "none_proposal",
               "rationale", "attempts", "error", "duplicate_of"]


# ---------------------------------------------------------------------------- prompt
def split_prompt(text: str) -> tuple[str, str]:
    """(system, user) from the prompt file; the RULES marker lines are not sent to the model."""
    if "=== SYSTEM ===" not in text or "=== USER ===" not in text:
        raise PipelineError("Prompt file: sections '=== SYSTEM ===' and '=== USER ===' are missing.")
    sys_part, _, user_part = text.partition("=== USER ===")
    system = sys_part.partition("=== SYSTEM ===")[2]
    system = "\n".join(ln for ln in system.splitlines() if ln.strip() not in MARKERS)
    return system.strip(), user_part.strip()


def render_user(template: str, codebook_json: str, context: list[str], qid: str, question: str) -> str:
    """Single-pass substitution: placeholders inside inserted texts are not substituted again."""
    ctx = "\n".join(f"{i}. {c}" for i, c in enumerate(context, start=1)) if context else "(keine)"
    vals = {"CODEBOOK_JSON": codebook_json, "CONTEXT": ctx, "QUESTION_ID": qid, "QUESTION": question}
    return PLACEHOLDER_RE.sub(lambda m: vals[m.group(1)], template)


# ---------------------------------------------------------------------------- output validation
def strip_fences(raw: str) -> str:
    t = raw.strip()
    m = re.match(r"^```[a-zA-Z]*\s*\n?(.*?)\n?```$", t, flags=re.S)
    return (m.group(1) if m else t).strip()


def validate_output(raw: str, qid: str, domain_ids: set[str]) -> tuple[dict | None, str | None]:
    """Returns (object, None) or (None, error message without any question text)."""
    try:
        obj = json.loads(strip_fences(raw))
    except (json.JSONDecodeError, ValueError) as exc:
        return None, f"kein gültiges JSON ({exc})"
    if not isinstance(obj, dict):
        return None, "die Antwort ist kein JSON-Objekt"
    if set(obj) != KEYS:
        missing, extra = sorted(KEYS - set(obj)), sorted(set(obj) - KEYS)
        return None, f"Schlüssel stimmen nicht (fehlend: {missing}, zusätzlich: {extra})"
    if obj["question_id"] != qid:
        return None, f"question_id muss {qid} sein"
    doms = obj["domains"]
    if not isinstance(doms, list) or not all(isinstance(d, str) for d in doms):
        return None, "domains muss eine Liste von Domänen-IDs sein"
    if len(set(doms)) != len(doms):
        return None, "domains enthält doppelte IDs"
    unknown = [d for d in doms if d not in domain_ids]
    if unknown:
        return None, f"unbekannte Domänen-IDs: {unknown}"
    nk = obj["no_knowledge_question"]
    if not isinstance(nk, bool):
        return None, "no_knowledge_question muss true oder false sein"
    prop = obj["none_proposal"]
    if nk:
        if doms:
            return None, "bei no_knowledge_question=true muss domains leer sein"
        if prop is not None:
            return None, "bei no_knowledge_question=true muss none_proposal null sein"
    elif not doms:
        if not isinstance(prop, str) or not prop.strip():
            return None, "ohne Domäne muss none_proposal ein nicht leerer Text sein"
        if len(prop.split()) > 5:
            return None, "none_proposal darf höchstens 5 Wörter haben"
    elif prop is not None:
        return None, "mit Domänen muss none_proposal null sein"
    if not isinstance(obj["rationale"], str) or not obj["rationale"].strip():
        return None, "rationale darf nicht leer sein"
    return obj, None


def status_of(obj: dict) -> str:
    if obj["no_knowledge_question"]:
        return NO_KNOWLEDGE
    return CODED if obj["domains"] else NO_DOMAIN


# ---------------------------------------------------------------------------- raw log (replay)
def replay(path: Path, domain_ids: set[str]) -> dict[str, dict]:
    """Per question: attempts, final status (or None), error, last valid parsed object."""
    state: dict[str, dict] = {}
    if not Path(path).exists():
        return state
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        s = state.setdefault(r["question_id"], {"attempts": 0, "final": None, "error": "", "obj": None})
        if r.get("final"):
            s["final"] = r["status"]
        else:
            s["attempts"] = max(s["attempts"], r["attempt"])
            s["error"] = r.get("error") or ""
            if r.get("parse_ok"):
                s["obj"], _ = validate_output(r["raw_response"], r["question_id"], domain_ids)
    return state


class RawLog:
    def __init__(self, path: Path) -> None:
        self.fh = open(path, "a", encoding="utf-8")

    def write(self, rec: dict) -> None:
        self.fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.fh.flush()

    def close(self) -> None:
        self.fh.close()


async def code_question(client, log: RawLog, qid: str, user: str, domain_ids: set[str], prev_attempts: int,
                        counters: dict) -> None:
    """Up to two attempts: an invalid answer is repeated once (with the error message), then 'fehlend'."""
    attempt, err = prev_attempts, None
    for k in (0, 1):
        prompt = user if k == 0 else user + "\n\n" + RETRY_MSG.format(err=err)
        attempt += 1
        rec = {"question_id": qid, "attempt": attempt, "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
               "model": client.model_name, "reported_model": None, "raw_response": None,
               "parse_ok": False, "error": None, "tokens_in": 0, "tokens_out": 0}
        try:
            comp = await client.complete(prompt)
        except LLMCallError as exc:
            rec["error"] = f"api: {exc}"
            log.write(rec)
            log.write({"question_id": qid, "final": True, "status": MISSING})
            counters["api_failed"] += 1
            return
        rec.update(reported_model=comp.reported_model, raw_response=comp.text,
                   tokens_in=comp.tokens_in, tokens_out=comp.tokens_out)
        obj, err = validate_output(comp.text, qid, domain_ids)
        rec["parse_ok"], rec["error"] = obj is not None, err
        log.write(rec)
        if obj is not None:
            log.write({"question_id": qid, "final": True, "status": status_of(obj)})
            return
    log.write({"question_id": qid, "final": True, "status": MISSING})


async def _run_all(settings, client, log, todo, users, domain_ids, state, total) -> dict:
    counters = {"api_failed": 0, "done": 0, "stopped": False}
    limit = float(settings["max_missing_share"]) * total
    queue: asyncio.Queue = asyncio.Queue()
    for q in todo:
        queue.put_nowait(q)

    async def worker() -> None:
        while not queue.empty() and not counters["stopped"]:
            q = queue.get_nowait()
            await code_question(client, log, q, users[q], domain_ids, state.get(q, {}).get("attempts", 0),
                                counters)
            counters["done"] += 1
            if counters["api_failed"] > limit:
                counters["stopped"] = True
            if counters["done"] % 25 == 0 or counters["done"] == len(todo):
                print(f"  {counters['done']} of {len(todo)} done")

    await asyncio.gather(*[worker() for _ in range(int(settings["max_concurrency"]))])
    return counters


# ---------------------------------------------------------------------------- run settings
def run_ids(cfg: dict) -> list[str]:
    return [r["id"] for r in cfg["coding"]["runs"]]


def run_settings(cfg: dict, run_id: str) -> dict:
    """Merge api defaults, coding defaults and the run's own block (the run wins)."""
    runs = {r["id"]: r for r in cfg["coding"]["runs"]}
    if run_id not in runs:
        raise PipelineError(f"Unknown run '{run_id}'. Defined in config.yaml: {', '.join(runs)}")
    defaults = {k: v for k, v in cfg["coding"].items() if k != "runs"}
    s = {**cfg["api"], **defaults, **runs[run_id]}
    s["model_name"] = model_name(s)
    s["rate_limit"] = [1, 0]  # LLooM batching semantics, unused here
    return s


def run_dir(cfg: dict, run_id: str) -> Path:
    return workdir(cfg) / "coding" / run_id


# ---------------------------------------------------------------------------- run
def run(cfg: dict, run_id: str, mock: bool = False, retry_missing: bool = False) -> int:
    if not mock:
        load_dotenv()
    s = run_settings(cfg, run_id)
    cb = load_codebook(cfg)
    domain_ids = {d["id"] for d in cb["domains"]}
    prompt_path = resolve(cfg["paths"]["code_prompt"])
    system, template = split_prompt(prompt_path.read_text(encoding="utf-8"))
    cb_json = json.dumps(codebook_for_prompt(cb), ensure_ascii=False, indent=1)
    prep = load_prepared(cfg)
    val_ids = load_sample_ids(cfg)
    originals = prep[prep["duplicate_of"] == ""]
    users = {r.question_id: render_user(template, cb_json, json.loads(r.context_json), r.question_id, r.text)
             for r in originals.itertuples(index=False)}
    total = len(users)

    out = run_dir(cfg, run_id)
    out.mkdir(parents=True, exist_ok=True)
    raw_path = out / "codes_raw.jsonl"
    state = replay(raw_path, domain_ids)
    todo = [q for q in users
            if state.get(q, {}).get("final") is None or (retry_missing and state[q]["final"] == MISSING)]
    print(f"run '{run_id}' · model {s['model_name']}{' (mock)' if mock else ''}")
    print(f"originals: {total} · already finished: {total - len(todo)} · open: {len(todo)}")

    elapsed = 0.0
    if todo:
        if mock:
            client = MockCodingClient(s["model_name"], sorted(domain_ids))
        else:
            client = llm.LLMClient(s, system, False)
        log = RawLog(raw_path)
        started = time.time()
        try:
            async def go():
                mode = s["json_mode"]
                if not mock:
                    if mode == "on":
                        client.set_json_mode(True)
                    elif mode == "off":
                        client.set_json_mode(False)
                    else:
                        await llm.probe_json_mode(client)
                return await _run_all(s, client, log, todo, users, domain_ids, state, total)
            counters = asyncio.run(go())
        finally:
            log.close()
        elapsed = round(time.time() - started, 1)
        state = replay(raw_path, domain_ids)
        if counters["stopped"]:
            raise PipelineError(f"Too many API failures ({counters['api_failed']} questions). Run stopped; "
                                "progress is kept, start again to resume.")
    pending = [q for q in users if state.get(q, {}).get("final") is None]
    if pending:
        raise PipelineError(f"{len(pending)} questions without a final record; run incomplete.")
    return _finish(cfg, run_id, s, prep, val_ids, state, elapsed, mock)


def _finish(cfg, run_id, s, prep, val_ids, state, elapsed, mock) -> int:
    out = run_dir(cfg, run_id)
    orig = {}
    for r in prep.itertuples(index=False):
        if not r.duplicate_of:
            st = state[r.question_id]
            orig[r.question_id] = (st, st["obj"] if st["final"] != MISSING else None)
    rows = []
    for r in prep.itertuples(index=False):
        st, obj = orig[r.duplicate_of or r.question_id]
        rows.append({"question_id": r.question_id, "session_id": r.session_id,
                     "is_validation": str(r.question_id in val_ids), "status": st["final"],
                     "domains": ";".join(obj["domains"]) if obj else "",
                     "none_proposal": (obj["none_proposal"] or "") if obj else "",
                     "rationale": obj["rationale"] if obj else "",
                     "attempts": 0 if r.duplicate_of else st["attempts"],
                     "error": st["error"] if st["final"] == MISSING else "", "duplicate_of": r.duplicate_of})
    counts = {k: 0 for k in STATUSES}
    for st, _ in orig.values():
        counts[st["final"]] += 1
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CSV_COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    (out / "codes_final.csv").write_bytes(buf.getvalue().encode("utf-8"))

    tokens, versions = [0, 0], set()
    for ln in (out / "codes_raw.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(ln)
        if not r.get("final"):
            tokens[0] += r["tokens_in"]
            tokens[1] += r["tokens_out"]
            if r.get("reported_model"):
                versions.add(r["reported_model"])
    n = sum(counts.values())
    share = counts[MISSING] / n if n else 0.0
    status = "needs_attention" if share > float(s["max_missing_share"]) else "ok"
    manifest = {"run_id": run_id, "role": s.get("role"), "model": s["model_name"], "mock": mock,
                "reported_models": sorted(versions), "date": date.today().isoformat(),
                "temperature": s["temperature"], "reasoning_effort": s.get("reasoning_effort"),
                "max_tokens": s.get("max_tokens"), "json_mode": s["json_mode"],
                "prompt_sha256": sha256_file(resolve(cfg["paths"]["code_prompt"])),
                "codebook_sha256": sha256_file(resolve(cfg["paths"]["codebook"])),
                "counts": counts, "missing_share": round(share, 4), "status": status,
                "tokens_in": tokens[0], "tokens_out": tokens[1], "last_run_seconds": elapsed}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    for k in STATUSES:
        print(f"  {k}: {counts[k]}")
    print(f"  coding status: {status}")
    if status == "needs_attention":
        print(f"  share of missing above threshold: python -m perspective2 code --run {run_id} --retry-missing")
    print(f"code: wrote {out.name}/codes_final.csv")
    return 0
