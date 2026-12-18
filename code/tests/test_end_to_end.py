"""Whole workflow (steps 1-6) in mock mode on the fictional example data, via the command line."""

import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def _cli(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-m", "perspective2", *args], cwd=cwd, capture_output=True,
                          text=True, check=False)


def test_full_run_mock(tmp_path):
    cfg_file = tmp_path / "cfg.yaml"  # example config with the workdir in a temporary folder
    work = tmp_path / "work"
    cfg_file.write_text(f"extends: example_data/config_example.yaml\npaths:\n  workdir: {work}\n", encoding="utf-8")
    c = ["--config", str(cfg_file)]
    steps = [["prepare"], ["sample"], ["lloom", "--mock-llm"], ["code", "--run", "all", "--mock-llm"],
             ["validate"], ["compare"]]
    for s in steps:
        r = _cli(*c, *s)
        assert r.returncode == 0, f"{s}: {r.stdout}\n{r.stderr}"

    for f in ["prepared.csv", "prepare_counts.json", "validation_sample.csv", "lloom/distill_bullets.csv",
              "results/validation_results.csv", "results/validation_summary.csv",
              "results/comparison_runs.csv", "results/comparison_domains.csv"]:
        assert (work / f).exists(), f
    for size in (3, 4, 5):  # example config: small cluster sizes
        for f in ["concepts.json", "concepts.csv", "cluster_assignments.csv", "manifest.json"]:
            assert (work / "lloom" / f"min{size}" / f).exists()
    for run in ("main", "gptoss", "mistral"):
        for f in ["codes_raw.jsonl", "codes_final.csv", "manifest.json"]:
            assert (work / "coding" / run / f).exists()

    counts = json.loads((work / "prepare_counts.json").read_text())
    assert counts["n_rows_raw"] == 50 and counts["n_empty"] == 1 and counts["n_duplicates"] == 1
    sample_ids = {ln.split(",")[0] for ln in (work / "validation_sample.csv").read_text().splitlines()
                  if ln.startswith("Q")}
    assert len(sample_ids) == 8
    # validation questions are not part of the induction
    bullets = pd.read_csv(work / "lloom" / "distill_bullets.csv", dtype=str)
    assert not sample_ids & set(bullets["question_id"])
    # coding: every prepared question has a row, no missing in mock mode
    codes = pd.read_csv(work / "coding" / "main" / "codes_final.csv", dtype=str, keep_default_na=False)
    assert len(codes) == 49 and (codes["status"] != "fehlend").all()
    # output format of the validation file
    val = pd.read_csv(work / "results" / "validation_results.csv")
    assert list(val.columns) == ["model", "role", "domain_id", "need_domain", "positives_reference",
                                 "positives_model", "tp", "fp", "fn", "precision", "recall", "f1", "alpha",
                                 "rating"]
    assert len(val) == 3 * 5 and set(val["role"]) == {"main", "comparison"}
    assert set(val["rating"]) <= {"reliable", "provisional", "unreliable", "not assessable"}


def test_sample_is_not_redrawn(example_cfg):
    from perspective2 import prepare, sample
    prepare.run(example_cfg)
    sample.run(example_cfg)
    p = sample.sample_path(example_cfg)
    first = p.read_text()
    sample.run(example_cfg)
    assert p.read_text() == first
