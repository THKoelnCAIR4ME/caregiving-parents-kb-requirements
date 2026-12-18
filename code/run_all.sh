#!/usr/bin/env bash
# Runs steps 1-6 one after the other.
#   ./run_all.sh --example     offline on the fictional example data (mock LLM, mock embeddings)
#   ./run_all.sh               real run with config.yaml (needs data/questions.xlsx, data/reference_coding.csv,
#                              the filled codebook, .env with API access)
# The steps use `uv run`; without uv set PYTHON="python" (a prepared virtual environment).
set -euo pipefail
cd "$(dirname "$0")"

PYTHON="${PYTHON:-uv run python}"
CONFIG=()
MOCK=()
if [[ "${1:-}" == "--example" ]]; then
  CONFIG=(--config example_data/config_example.yaml)
  MOCK=(--mock-llm)
fi

run() { echo "== $*"; $PYTHON -m perspective2 ${CONFIG[@]+"${CONFIG[@]}"} "$@"; }

run prepare                          # 1  IDs, context, empty questions, exact duplicates
run sample                           # 2  validation sample (100 questions, seed 20261128)
run lloom ${MOCK[@]+"${MOCK[@]}"}               # 3  LLooM: Distill once, min cluster sizes 20/30/50
run code --run all ${MOCK[@]+"${MOCK[@]}"}      # 4  coding: main run and the comparison runs
run validate                         # 5  validation against the reference coding
run compare                          # 6  comparison of the coding runs
echo "Done. Results: see the workdir (results/ subfolder)."
