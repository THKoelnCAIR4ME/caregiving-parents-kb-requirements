# Perspective 2: Legend

This folder documents how the need domains of Perspective 2 (Section 5 of the paper) were induced from the parents' questions and how the coding was assessed.

| File | Content |
|---|---|
| `lloom_run_c20.md`, `lloom_run_c30.md`, `lloom_run_c50.md` | The three LLooM runs with their parameters and the concepts they produced |
| `concept_assignment.csv` | All 105 concepts with their category and, for domain concepts, the need domain they were assigned to |
| `codebook_de.md` | The frozen codebook of 20 need domains (German, as used for coding) |
| `validation_results.csv` | Agreement of the three coding runs with the blind reference coding |

The parents' questions, their IDs and the codes per question are not included for data protection reasons. All files contain only concepts, rules and aggregated figures.

## Procedure

1. Of the 1,023 questions, a validation sample of 100 questions (seeded, at most one per chat session) was drawn before any analysis and excluded from codebook development.
2. LLooM induced candidate concepts from the remaining 923 questions in three runs with minimum cluster sizes of 20, 30 and 50.
3. The first author assigned the pooled 105 concepts to candidate domains or discarded them, following the consolidation rules below, and consolidated the candidates into 18 need domains (`concept_assignment.csv`).
4. A coverage check on 30 randomly drawn questions outside the validation sample led to D19 and D20 and to refined rules of adjacent domains. The codebook was then frozen (`codebook_de.md`).
5. GPT-5.5 (main run), gpt-oss-120b and Mistral Small 4 (119B) coded all questions against the frozen codebook with the same prompt. All models were accessed via KI:connect.nrw.
6. The first author coded the 100 validation questions blind. His codes serve as the reference (`validation_results.csv`).

## lloom_runs/

Each file reports one run: models, embedding model, seed term, LLooM parameters, clustering settings, hashes of the input data and of the validation sample, the number of questions after each filtering step, technical figures (calls, retries, runtime) and the concepts with name and criterion.

- The three runs share the same distill step (the summaries of the questions), which was run once and reused. They differ in clustering and synthesis.
- Concept IDs are prefixed with the run (`C20-`, `C30-`, `C50-`), so they are unique across runs.
- The UMAP random seed was fixed; the language model steps are not fully deterministic.

## concept_assignment.csv

- `concept_id`, `run`, `min_cluster_size`, `name`, `criterion`: the concept as reported in the run files.
- `cluster`, `cluster_size`: LLooM cluster from which the concept was synthesised. **outliers** marks the outlier cluster; its size is the number of outlier bullets.
- `outlier_only`: **yes** if the concept stems only from the outlier cluster.
- `category`:
  - **domain**: an area of knowledge that an advisory service would need to answer the question
  - **question type**: the kind of question rather than its subject (e.g. a procedure or a condition)
  - **meta**: statements about the chatbot or the conversation
- `domain_id`: need domain the concept was assigned to (domain concepts only).

## Consolidation rules

These rules were fixed before the concept pool was inspected:

- Each concept is assigned to exactly one category (domain, question type or meta). Only domain concepts are assigned to a need domain.
- Every need domain has a German and an English name, a definition, inclusion and exclusion rules and 3 to 5 example questions. Example questions must not come from validation sessions or from the coverage check, and none may be used twice.
- At most 30 need domains; the target range is 8 to 20.
- A need domain that rests only on outlier concepts needs at least one question from the coverage check. A need domain without any concept also needs an entry in the change log.
- Coverage check: each of 30 randomly drawn questions outside the validation sample receives need domains, the code "no knowledge question" or a note on a missing domain. If more than 3 knowledge questions have no domain, a second check on another 30 questions follows.

Result: 71 concepts were assigned to 18 need domains, and 34 discarded (33 question types, 1 meta). The coverage check found 2 knowledge questions without a domain, which led to D19 and D20 (see the change log in `codebook_de.md`). No second check was needed.

## codebook_de.md

The codebook is reproduced in German, the language of the questions and of the coding prompt. See the introduction of the file for the coding rules and for how quoted fragments of questions are handled.

## validation_results.csv

- `model`, `role`: GPT-5.5 is the main run, whose codes are reported in the paper. gpt-oss-120b (which had generated the LLooM concepts) and Mistral Small 4 (119B) are comparison runs with the same prompt.
- `positives_reference`, `positives_model`: number of validation questions coded with the domain by the reference and by the model.
- `tp`, `fp`, `fn`: questions coded with the domain by both, only by the model, only by the reference.
- `precision`, `recall`, `f1`: computed per domain against the reference. Empty cells mark values that cannot be computed because there are no positive codes.
- `alpha`: Krippendorff's α per domain, computed on the binary decision (domain assigned or not) for the 100 validation questions.
- `rating` (thresholds fixed before coding, following Krippendorff 2004):
  - **reliable**: α ≥ 0.80
  - **provisional**: 0.667 ≤ α < 0.80
  - **unreliable**: α < 0.667
  - **not assessable**: fewer than 5 positive reference codes
- Row `no_knowledge_question`: agreement on the residual code "no knowledge question" as counts only.
- Row `macro`: macro-F1 over the 7 assessable domains.

As the first author developed the codebook, the results show agreement with its author rather than independent inter-coder reliability. The comparison with two nursing experts is reported in the paper.
