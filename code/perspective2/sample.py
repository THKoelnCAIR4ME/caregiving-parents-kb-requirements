"""Step 2: draw the validation sample (fixed seed) and exclude it from the induction.

Draw: sessions of all non-empty, non-duplicate questions are sorted, shuffled with random.Random(seed),
the first `size` sessions are taken and one question is drawn at random from each (so at most one
question per session). The sample file is written once and never re-drawn; to draw again, delete
it by hand. Console output: counts only.
"""

from __future__ import annotations

import random

import pandas as pd

from .common import PipelineError, ids_hash, workdir
from .prepare import load_prepared


def draw(candidates: pd.DataFrame, seed: int, size: int) -> list[str]:
    rng = random.Random(seed)
    sessions = sorted(candidates["session_id"].unique())
    rng.shuffle(sessions)
    chosen = []
    for sid in sessions[:size]:
        pool = candidates.loc[candidates["session_id"] == sid, "question_id"].tolist()
        chosen.append(rng.choice(pool))
    return sorted(chosen)


def sample_path(cfg: dict):
    return workdir(cfg) / "validation_sample.csv"


def read_sample(path) -> tuple[dict[str, str], list[str]]:
    """(header meta, question_ids) of a sample file with '# key=value' header lines."""
    meta, ids = {}, []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            k, _, v = ln[1:].strip().partition("=")
            meta[k.strip()] = v.strip()
        elif ln.strip() and not ln.startswith("question_id"):
            ids.append(ln.split(",")[0].strip())
    return meta, ids


def load_sample_ids(cfg: dict) -> set[str]:
    p = sample_path(cfg)
    if not p.exists():
        raise PipelineError("validation_sample.csv missing. Run step 2 first: python -m perspective2 sample")
    meta, ids = read_sample(p)
    if ids_hash(ids) != meta.get("sha256_ids"):
        raise PipelineError("validation_sample.csv was modified (sha256_ids does not match).")
    return set(ids)


def run(cfg: dict) -> int:
    prep = load_prepared(cfg)
    path = sample_path(cfg)
    if path.exists():
        _, ids = read_sample(path)
        print(f"sample: {path.name} exists ({len(ids)} questions), not re-drawn.")
        load_sample_ids(cfg)
        return 0
    seed, size = int(cfg["seed"]), int(cfg["validation_sample"]["size"])
    candidates = prep[prep["duplicate_of"] == ""]
    chosen = draw(candidates, seed, size)
    if len(chosen) < size:
        print(f"WARNING: only {len(chosen)} sessions available (requested {size}).")
    sess_of = dict(zip(candidates["question_id"], candidates["session_id"]))
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(f"# validation sample, never re-drawn\n# seed={seed}\n# n={len(chosen)}\n"
                f"# sha256_ids={ids_hash(chosen)}\n")
        f.write("question_id,session_id\n")
        for q in chosen:
            f.write(f"{q},{sess_of[q]}\n")
    print(f"  n_validation: {len(chosen)}  sessions: {len({sess_of[q] for q in chosen})}")
    print(f"sample: wrote {path.name}")
    return 0
