"""Step 1: prepare the input (IDs, context, empty questions, exact duplicates).

Writes <workdir>/prepared.csv and <workdir>/prepare_counts.json. Console output: counts only.
"""

from __future__ import annotations

import json

import pandas as pd

from .common import (
    PipelineError,
    build_context,
    find_duplicates,
    make_question_ids,
    read_input,
    resolve,
    sha256_file,
    workdir,
)

COLUMNS = ["question_id", "session_id", "position", "text", "context_json", "duplicate_of"]


def run(cfg: dict) -> int:
    c = cfg["input"]
    path = resolve(cfg["paths"]["input"])
    raw = read_input(path, c.get("sheet"))
    missing = [x for x in (c["session_col"], c["question_col"]) if x not in raw.columns]
    if missing:
        raise PipelineError(f"Columns missing in the input file: {missing}")

    df = pd.DataFrame({"session_id": raw[c["session_col"]].astype(str).str.strip(),
                       "question": raw[c["question_col"]].astype(str)})
    df["question_id"] = make_question_ids(len(df))                      # IDs in file order, incl. empty rows
    df["context_list"] = build_context(df["session_id"], df["question"], int(c["context_window"]))
    df["empty"] = df["question"].str.strip() == ""
    dup_idx = find_duplicates(df["question"], df["context_list"], df["empty"])
    ids = df["question_id"].tolist()
    df["duplicate_of"] = [ids[i] if i is not None else "" for i in dup_idx]

    n_raw, n_empty = len(df), int(df["empty"].sum())
    df = df[~df["empty"]].copy()
    df["position"] = df.groupby("session_id").cumcount() + 1
    df["context_json"] = [json.dumps(x, ensure_ascii=False) for x in df["context_list"]]
    df["text"] = df["question"].str.strip()
    out = df[COLUMNS].reset_index(drop=True)

    wd = workdir(cfg)
    out.to_csv(wd / "prepared.csv", index=False)
    orig = out["duplicate_of"] == ""
    counts = {"n_rows_raw": n_raw, "n_empty": n_empty, "n_duplicates": int((~orig).sum()),
              "n_originals": int(orig.sum()), "n_sessions": int(out["session_id"].nunique()),
              "input_sha256": sha256_file(path)}
    (wd / "prepare_counts.json").write_text(json.dumps(counts, indent=1), encoding="utf-8")
    for k, v in counts.items():
        print(f"  {k}: {v if k != 'input_sha256' else str(v)[:16] + '...'}")
    print(f"prepare: wrote {wd.name}/prepared.csv")
    return 0


def load_prepared(cfg: dict) -> pd.DataFrame:
    p = workdir(cfg) / "prepared.csv"
    if not p.exists():
        raise PipelineError("prepared.csv missing. Run step 1 first: python -m perspective2 prepare")
    return pd.read_csv(p, dtype=str, keep_default_na=False)
