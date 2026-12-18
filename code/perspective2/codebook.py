"""Loading and checking the frozen codebook (YAML) and building its JSON form for the coding prompt."""

from __future__ import annotations

import re

import yaml

from .common import PipelineError, resolve

DOMAIN_FIELDS = ["id", "name_de", "name_en", "definition", "include", "exclude"]
ID_RE = re.compile(r"^D\d{2}$")
REST_CODES = ["keine_wissensfrage", "keine_domaene"]


def load_codebook(cfg: dict, path=None) -> dict:
    p = resolve(path or cfg["paths"]["codebook"])
    if not p.exists():
        raise PipelineError(f"Codebook not found: {p}")
    cb = yaml.safe_load(p.read_text(encoding="utf-8"))
    problems = []
    domains = (cb or {}).get("domains") or []
    if not domains:
        problems.append("no domains")
    seen = set()
    for i, d in enumerate(domains, start=1):
        for f in DOMAIN_FIELDS:
            if not str(d.get(f) or "").strip():
                problems.append(f"domain #{i}: field '{f}' is empty")
        did = str(d.get("id") or "")
        if did and not ID_RE.match(did):
            problems.append(f"domain #{i}: id '{did}' does not match D01..D99")
        if did in seen:
            problems.append(f"duplicate id {did}")
        seen.add(did)
    if problems:
        shown = "; ".join(problems[:6]) + (" ..." if len(problems) > 6 else "")
        raise PipelineError(
            f"Codebook {p.name} is incomplete ({shown}). The file shipped as codebook/codebook_de.yaml is "
            "a template: fill it in or generate it with scripts/import_codebook.py (see README).")
    return cb


def codebook_for_prompt(cb: dict) -> list[dict]:
    """id, name (= name_de), definition, include, exclude; `examples` (texts) only if the file has them."""
    out = []
    for d in cb["domains"]:
        item = {"id": d["id"], "name": d["name_de"], "definition": d["definition"],
                "include": d["include"], "exclude": d["exclude"]}
        if d.get("examples"):
            item["examples"] = [e["text"] if isinstance(e, dict) else str(e) for e in d["examples"]]
        out.append(item)
    return out
