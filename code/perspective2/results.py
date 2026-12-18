"""Step 5 (validate) and step 6 (compare): CSV outputs with English column names in <workdir>/results/."""

from __future__ import annotations

import csv
import itertools
import json
from pathlib import Path

import pandas as pd

from .codebook import load_codebook
from .coding import MISSING, STATUSES, run_dir, run_ids, run_settings
from .common import PipelineError, resolve, workdir
from .metrics import alpha_binary, domain_metrics, macro_f1
from .sample import load_sample_ids

VALIDATION_COLUMNS = ["model", "role", "domain_id", "need_domain", "positives_reference", "positives_model",
                      "tp", "fp", "fn", "precision", "recall", "f1", "alpha", "rating"]
REFERENCE_STATUSES = {"kodiert", "keine_domaene", "keine_wissensfrage"}


def results_dir(cfg: dict) -> Path:
    d = workdir(cfg) / "results"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _r(x, nd=4):
    return "" if x is None else round(x, nd)


def _write(path: Path, header: list[str], rows: list[list]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def load_codes(cfg: dict, run_id: str) -> pd.DataFrame:
    p = run_dir(cfg, run_id) / "codes_final.csv"
    if not p.exists():
        raise PipelineError(f"No coding result for run '{run_id}'. Run: python -m perspective2 code --run {run_id}")
    return pd.read_csv(p, dtype=str, keep_default_na=False)


def _domset(s: str) -> set[str]:
    return set(filter(None, s.split(";")))


# ---------------------------------------------------------------------------- reference coding
def load_reference(cfg: dict, domain_ids: set[str], val_ids: set[str]) -> dict[str, set]:
    """CSV with columns question_id, status (kodiert | keine_domaene | keine_wissensfrage), domains
    (';'-separated IDs). All problems are collected and reported together."""
    p = resolve(cfg["paths"]["reference_coding"])
    if not p.exists():
        raise PipelineError(f"Reference coding not found: {p}")
    df = pd.read_csv(p, dtype=str, keep_default_na=False, comment="#")
    missing_cols = {"question_id", "status", "domains"} - set(df.columns)
    if missing_cols:
        raise PipelineError(f"Reference coding: columns missing: {sorted(missing_cols)}")
    errs = []
    ids = df["question_id"].tolist()
    if len(set(ids)) != len(ids):
        errs.append("duplicate question_id values")
    if set(ids) != val_ids:
        errs.append(f"question_ids differ from the validation sample ({len(set(ids) - val_ids)} unknown, "
                    f"{len(val_ids - set(ids))} missing)")
    ref = {}
    for r in df.itertuples(index=False):
        doms = _domset(r.domains)
        if r.status not in REFERENCE_STATUSES:
            errs.append(f"{r.question_id}: invalid status '{r.status}'")
        if (r.status == "kodiert") != bool(doms):
            errs.append(f"{r.question_id}: status 'kodiert' needs domains, other statuses must have none")
        if doms - domain_ids:
            errs.append(f"{r.question_id}: unknown domain IDs {sorted(doms - domain_ids)}")
        ref[r.question_id] = doms
    if errs:
        raise PipelineError("Reference coding invalid:\n  " + "\n  ".join(errs[:15]))
    return ref


# ---------------------------------------------------------------------------- validate
def validate(cfg: dict, runs: list[str] | None = None) -> int:
    cb = load_codebook(cfg)
    domain_ids = {d["id"] for d in cb["domains"]}
    names = {d["id"]: d["name_en"] for d in cb["domains"]}
    val_ids = load_sample_ids(cfg)
    ref = load_reference(cfg, domain_ids, val_ids)
    thr = cfg["validation"]
    out = results_dir(cfg)
    for rid in runs or run_ids(cfg):
        s = run_settings(cfg, rid)
        codes = load_codes(cfg, rid)
        val = codes[(codes["duplicate_of"] == "") & (codes["question_id"].isin(val_ids))]
        status = dict(zip(val["question_id"], val["status"]))
        model_sets = {q: _domset(d) for q, d in zip(val["question_id"], val["domains"])}
        base = sorted(q for q in ref if status[q] != MISSING)
        rows = [domain_metrics(d["id"], ref, model_sets, base, thr) for d in cb["domains"]]
        _write(out / f"validation_{rid}.csv", VALIDATION_COLUMNS,
               [[s["model_name"], s["role"], r["domain_id"], names[r["domain_id"]], r["positives_reference"],
                 r["positives_model"], r["tp"], r["fp"], r["fn"], _r(r["precision"]), _r(r["recall"]),
                 _r(r["f1"]), _r(r["alpha"]), r["rating"]] for r in rows])
        n_ok, mf1 = macro_f1(rows)
        (out / f"validation_{rid}_summary.json").write_text(json.dumps(
            {"run": rid, "model": s["model_name"], "role": s["role"], "n_validation": len(ref),
             "n_base": len(base), "n_missing": len(ref) - len(base), "n_assessable_domains": n_ok,
             "macro_f1": _r(mf1)}, indent=1), encoding="utf-8")
        print(f"  {rid}: base {len(base)} of {len(ref)} validation questions, {n_ok} assessable domains, "
              f"macro-F1 {_r(mf1) if mf1 is not None else '-'}")
    # combined files over all runs validated so far, in config order
    combined, summaries = [], []
    for rid in run_ids(cfg):
        p, sp = out / f"validation_{rid}.csv", out / f"validation_{rid}_summary.json"
        if p.exists():
            combined += [list(r) for r in csv.reader(open(p, encoding="utf-8"))][1:]
            summaries.append(json.loads(sp.read_text(encoding="utf-8")))
    _write(out / "validation_results.csv", VALIDATION_COLUMNS, combined)
    _write(out / "validation_summary.csv",
           ["model", "role", "n_validation", "n_base", "n_missing", "n_assessable_domains", "macro_f1"],
           [[x["model"], x["role"], x["n_validation"], x["n_base"], x["n_missing"],
             x["n_assessable_domains"], x["macro_f1"]] for x in summaries])
    print(f"validate: wrote results/validation_results.csv, validation_summary.csv ({len(summaries)} run(s))")
    return 0


# ---------------------------------------------------------------------------- compare
def compare(cfg: dict, runs: list[str] | None = None) -> int:
    runs = list(dict.fromkeys(runs or run_ids(cfg)))
    if len(runs) < 2:
        raise PipelineError("compare needs at least two runs.")
    cb = load_codebook(cfg)
    data = {r: load_codes(cfg, r) for r in runs}
    data = {r: d[d["duplicate_of"] == ""].set_index("question_id") for r, d in data.items()}
    ids = [set(d.index) for d in data.values()]
    if any(i != ids[0] for i in ids[1:]):
        raise PipelineError("The runs do not contain the same questions; comparison not possible.")
    sets = {r: {q: _domset(x) for q, x in d["domains"].items()} for r, d in data.items()}
    know = {r: int(d["status"].isin(["kodiert", "keine_domaene"]).sum()) for r, d in data.items()}
    miss = {r: set(d.index[d["status"] == MISSING]) for r, d in data.items()}
    pairs = list(itertools.combinations(runs, 2))
    base = {p: sorted(ids[0] - miss[p[0]] - miss[p[1]]) for p in pairs}
    names = {r: run_settings(cfg, r) for r in runs}

    out = results_dir(cfg)
    _write(out / "comparison_runs.csv",
           ["run", "role", "model", "n_questions", "n_knowledge_questions", "coded", "no_domain",
            "no_knowledge_question", "missing"],
           [[r, names[r]["role"], names[r]["model_name"], len(data[r]), know[r]]
            + [int((data[r]["status"] == st).sum()) for st in STATUSES] for r in runs])
    header = ["domain_id", "need_domain"] + [f"{k}_{r}" for r in runs for k in ("n", "pct")]
    for a, b in pairs:
        header += [f"both_{a}_{b}", f"only_{a}_{b}_{a}", f"only_{a}_{b}_{b}", f"alpha_{a}_{b}"]
    rows = []
    for d in cb["domains"]:
        did = d["id"]
        line = [did, d["name_en"]]
        for r in runs:
            c = sum(did in s for s in sets[r].values())
            line += [c, round(100 * c / know[r], 1) if know[r] else ""]
        for a, b in pairs:
            both = only_a = only_b = 0
            for q in base[(a, b)]:
                x, y = did in sets[a][q], did in sets[b][q]
                both += x and y
                only_a += x and not y
                only_b += y and not x
            line += [both, only_a, only_b,
                     _r(alpha_binary(len(base[(a, b)]), 2 * both + only_a + only_b, only_a + only_b))]
        rows.append(line)
    _write(out / "comparison_domains.csv", header, rows)
    for (a, b), n in base.items():
        print(f"  pair {a}/{b}: {len(n)} questions where both runs are not missing")
    print("compare: wrote results/comparison_runs.csv, comparison_domains.csv")
    return 0
