"""Command line: python -m perspective2 <command> [options]

  prepare   step 1  IDs, context, empty questions, exact duplicates
  sample    step 2  validation sample (seed from config), excluded from the induction
  lloom     step 3  concept induction (Distill once, then Cluster/Synthesize/Review per min cluster size)
  code      step 4  code all questions against the frozen codebook (one run per call, or --run all)
  validate  step 5  precision/recall/F1/alpha per domain against the reference coding
  compare   step 6  compare coding runs
"""

from __future__ import annotations

import argparse
import sys

from . import coding, lloom_step, prepare, results, sample
from .common import PipelineError, load_config


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="perspective2", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=None, help="config file (default: config.yaml in the export root)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("prepare")
    sub.add_parser("sample")
    p = sub.add_parser("lloom")
    p.add_argument("--mock-llm", action="store_true", help="offline: mock LLM and mock embeddings")
    p.add_argument("--min-sizes", type=int, nargs="+", default=None,
                   help="minimum cluster sizes (default: lloom.min_cluster_sizes)")
    p = sub.add_parser("code")
    p.add_argument("--run", default="main", help="run id from config.yaml, or 'all' (default: main)")
    p.add_argument("--mock-llm", action="store_true", help="offline: deterministic dummy answers")
    p.add_argument("--retry-missing", action="store_true", help="repeat questions whose status is 'fehlend'")
    p = sub.add_parser("validate")
    p.add_argument("--runs", nargs="+", default=None, help="run ids (default: all runs)")
    p = sub.add_parser("compare")
    p.add_argument("--runs", nargs="+", default=None, help="run ids (default: all runs)")
    a = ap.parse_args(argv)
    try:
        cfg = load_config(a.config)
        if a.cmd == "prepare":
            return prepare.run(cfg)
        if a.cmd == "sample":
            return sample.run(cfg)
        if a.cmd == "lloom":
            return lloom_step.run(cfg, mock=a.mock_llm, sizes=a.min_sizes)
        if a.cmd == "code":
            runs = coding.run_ids(cfg) if a.run == "all" else [a.run]
            return max(coding.run(cfg, r, mock=a.mock_llm, retry_missing=a.retry_missing) for r in runs)
        if a.cmd == "validate":
            return results.validate(cfg, a.runs)
        return results.compare(cfg, a.runs)
    except PipelineError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
