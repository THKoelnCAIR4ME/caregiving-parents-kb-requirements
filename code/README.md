# Perspective 2 pipeline: need domains from parents' questions

Code supplement for the ESWC 2027 paper (Section 5, Perspective 2). The pipeline derives **need domains**
(the knowledge areas an expert advisory service would need in order to answer a question) from parents'
questions: it induces candidate concepts with LLooM, codes every question against a frozen codebook with
one LLM, validates the coding against a reference coding and compares several coding runs.

> **The real questions are not part of this repository** (privacy). `example_data/` contains a small
> *fictional* corpus in the same format, so that the whole workflow can be run offline.
> The consolidation of LLooM concepts into the codebook and the derivation of requirements from the
> domains were done by hand and are not automated; the codebook enters the pipeline as a finished file.

## Workflow

| Step | Command | What it does |
|---|---|---|
| 1 | `prepare` | read the input, assign question IDs (`Q0001`, ...), drop empty questions, flag exact duplicates, build the context (up to 3 preceding questions of the same session) |
| 2 | `sample` | draw the validation sample (100 questions, at most one per session, seed 20261128); it is excluded from the induction |
| 3 | `lloom` | LLooM 0.8.2.1: Distill runs **once**, then Cluster + Synthesize + Review for minimum cluster sizes 20, 30 and 50 (Score is not used) |
| 4 | `code` | code all questions against the frozen codebook: one model, one call per question, multi-label |
| 5 | `validate` | precision, recall, F1 and Krippendorff's alpha per domain against the reference coding |
| 6 | `compare` | compare several coding runs (counts per domain, pairwise agreement) |

## Requirements

- Python 3.12, [uv](https://docs.astral.sh/uv/)
- an OpenAI-compatible endpoint for steps 3 and 4 (not needed with `--mock-llm`)
- disk space for PyTorch / sentence-transformers (several GB); the embedding model
  `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` is downloaded once from Hugging Face in step 3

## Installation

```bash
uv sync                      # installs the pinned dependencies (uv.lock), incl. text-lloom==0.8.2.1
cp .env.example .env         # then fill in the endpoint, the key and the model names
```

## Configuration

Everything is set in `config.yaml` (relative paths refer to this folder). Credentials are read **only**
from environment variables or `.env` (never commit `.env`):

| Variable | Meaning |
|---|---|
| `OPENAI_BASE_URL`, `OPENAI_API_KEY` | OpenAI-compatible endpoint and key |
| `MODEL_LLOOM` | model for the LLooM operators (default in config: `gpt-oss-120b`) |
| `MODEL_CODING` | model of the main coding run (default: `gpt-5.5`, reasoning effort `low`) |
| `MODEL_CODING_GPTOSS`, `MODEL_CODING_MISTRAL` | models of the two comparison runs (defaults: `gpt-oss-120b`, `mistral-small-4-119b`) |

An environment variable overrides the model name in `config.yaml`; use the names your endpoint expects.
Fixed settings (see `config.yaml`): seed and UMAP `random_state` 20261128, temperature 0 (not sent for the
reasoning model of the main run), LLooM parameters `filter_n_quotes=1`, `summ_n_bullets=1`,
`synth_n_concepts=5`, no session context in the induction, the seed term
*"knowledge domain an expert advisory service would need to answer the question"*.

## Input files

**Questions** (`paths.input`; `.xlsx` first sheet, or UTF-8 CSV with comma separator and a header row;
lines starting with `#` are ignored in CSV): one row per question, in chronological order within the
session.

| Column | Content |
|---|---|
| `id` | session identifier (rows of one session share it) |
| `question` | question text (empty rows are removed) |

Column names are configurable (`input.session_col`, `input.question_col`).

**Codebook** (`paths.codebook`, YAML): `domains` with `id` (`D01`...), `name_de`, `name_en`, `definition`,
`include`, `exclude`, plus the two rest codes `keine_wissensfrage` and `keine_domaene` (documented under
`rest_codes`; the model reports them through its output fields). `codebook/codebook_de.yaml` is a template
that must be filled before steps 4 to 6 can run (`scripts/import_codebook.py` converts a codebook JSON
with these fields). The prompt receives `id`, `name` (= `name_de`), `definition`, `include`, `exclude`
of each domain, and `examples` if a domain has them.

**Coding prompt** (`prompts/code_prompt_de.md`): German, used verbatim; the two `RULES` marker lines
are not sent to the model.

**Reference coding** (`paths.reference_coding`, CSV): one row per validation question, columns
`question_id`, `status` (`kodiert`, `keine_domaene` or `keine_wissensfrage`) and `domains`
(`;`-separated domain IDs; empty unless the status is `kodiert`). The IDs must be exactly those of
`<workdir>/validation_sample.csv`, so the reference coding is made after step 2.

## Running

Offline demonstration on the fictional example data (mock LLM and mock embeddings, no network):

```bash
./run_all.sh --example          # steps 1-6; results in work_example/
```

Real run (steps 1-6 one after the other, or call the steps individually):

```bash
python -m perspective2 prepare
python -m perspective2 sample
python -m perspective2 lloom                  # --mock-llm for the offline smoke test, --min-sizes 20 30 50
python -m perspective2 code --run main        # main run; --run gptoss | mistral | all
python -m perspective2 validate               # --runs main gptoss ...
python -m perspective2 compare                # --runs main gptoss ...
# use `uv run python -m perspective2 ...` if the environment is not activated;
# add `--config example_data/config_example.yaml` (before the command) for the example data
```

Step 4 can be resumed: finished questions are skipped (`codes_raw.jsonl` is the source of truth);
`--retry-missing` repeats questions that ended as `fehlend`. An invalid model answer is repeated once,
then the question counts as missing.

## Outputs (`paths.workdir`, default `work/`)

| File | Step | Content |
|---|---|---|
| `prepared.csv`, `prepare_counts.json` | 1 | prepared questions (`duplicate_of` marks exact copies), counts |
| `validation_sample.csv` | 2 | the drawn question IDs with a hash header |
| `lloom/distill_bullets.csv`, `lloom/min<N>/concepts.{json,csv}`, `cluster_assignments.csv`, `manifest.json` | 3 | Distill output and, per minimum cluster size, the reviewed concepts and cluster IDs |
| `coding/<run>/codes_raw.jsonl`, `codes_final.csv`, `manifest.json` | 4 | every model attempt; one row per question (status, domains, rationale); model and settings |
| `results/validation_results.csv` | 5 | `model, role, domain_id, need_domain, positives_reference, positives_model, tp, fp, fn, precision, recall, f1, alpha, rating` |
| `results/validation_summary.csv` | 5 | per run: base size, assessable domains, macro-F1 over the assessable domains |
| `results/comparison_runs.csv`, `comparison_domains.csv` | 6 | status counts per run; per domain count and share per run and pairwise alpha |

Rating: `reliable` (alpha >= 0.80), `provisional` (>= 0.667), otherwise `unreliable`;
`not assessable` with fewer than 5 positive reference codes. Everything under `work*/` and the question
data derived from real input (bullets, concepts, codes) stays local and is git-ignored.
The console prints counts and IDs only, never question texts.

## Tests

```bash
uv run pytest        # unit tests and the whole workflow in mock mode on the example data
```

## Reproducibility notes

- **LLM steps are not deterministic.** Even with temperature 0 and fixed seeds, hosted models can return
  different answers between calls and model versions, so concepts (step 3) and codes (step 4) will differ
  somewhat from the runs reported in the paper. The reported model version is stored in each coding manifest.
- Deterministic parts: preparation, the validation draw, the UMAP `random_state`, the metrics.
- The validation draw depends on the input file; it is written once and never re-drawn automatically.

## License

To be decided (see `LICENSE`).
