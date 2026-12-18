# Benefits, Deadlines and Responsibilities: Requirements for a Semantic Knowledge Base Supporting Caregiving Parents

Supplemental material for a paper submitted to ESWC 2027 (In-Use Track). The paper is under review.

The study derives technology-neutral requirements for a knowledge base that supports caregiving parents, and relates them to semantic technologies. Two complementary perspectives are combined:

- **Perspective 1** derives requirements from the characteristics of the target group, using findings from three published reviews on parents of children with health conditions.
- **Perspective 2** derives requirements from the need domains found in parents' questions to a chatbot. A need domain is the area of knowledge required to answer a question asked by a caregiving parent.
- **Synthesis** merges both sets of requirements, maps them to semantic technologies, and compares them with literature systems and existing solutions in Germany.

## Repository Structure

| Directory | Content | Paper section |
|---|---|---|
| [`perspective1/`](perspective1/) | Study ratings, findings, characteristics and requirements | Section 4 - Perspective 1: Target-Group Characteristics and Requirements |
| [`prespective2/`](prespective2/) | LLooM runs, concept assignment, codebook, validation results (the directory name is spelled this way in the repository) | Section 5 - Perspective 2: Need Domains and Requirements |
| [`synthesis/`](synthesis/) | Literature search, screening, existing solutions | Section 6 - Synthesis and Semantic Technology Mapping |
| [`code/`](code/) | Computational workflow for Perspective 2 | Section 5 |

## Supplementary Material

Each folder has a legend that defines all columns, values and decision rules.

**Perspective 1** ([`legend.md`](perspective1/legend.md)): evidence chain requirement -> characteristic -> finding -> study.
- [`studies.csv`](perspective1/studies.csv): 57 primary studies rated for fit with the target group
- [`findings.csv`](perspective1/findings.csv): 129 extracted findings (114 included)
- [`characteristics.csv`](perspective1/characteristics.csv): 13 target-group characteristics
- [`requirements.csv`](perspective1/requirements.csv): requirements R-01 to R-12

**Perspective 2** ([`legend.md`](prespective2/legend.md)):
- LLooM concept induction runs with minimum cluster sizes 20, 30 and 50: [`lloom_run_c20.md`](prespective2/lloom_run_c20.md), [`lloom_run_c30.md`](prespective2/lloom_run_c30.md), [`lloom_run_c50.md`](prespective2/lloom_run_c50.md)
- [`concept_assignment.csv`](prespective2/concept_assignment.csv): consolidation of 105 concepts into need domains
- [`codebook_de.md`](prespective2/codebook_de.md): the frozen German codebook of 20 need domains, with change log
- [`validation_results.csv`](prespective2/validation_results.csv): agreement of three coding runs (GPT-5.5, gpt-oss-120b, Mistral Small 4) with the reference coding of 100 validation questions

**Synthesis** ([`legend.md`](synthesis/legend.md)):
- [`source_flow.md`](synthesis/source_flow.md): how the reviews, the own search and the literature systems relate
- [`searches.csv`](synthesis/searches.csv) and [`screening_studies.csv`](synthesis/screening_studies.csv): search documentation and screening of 30 studies
- [`existing_solutions.csv`](synthesis/existing_solutions.csv): 11 existing solutions in Germany with their assessment

## Reproducibility

| Step | Type | What the material allows |
|---|---|---|
| Study rating, finding extraction, grouping into characteristics, derivation of requirements | Manual | Traceable through IDs in `perspective1/` |
| Literature search, screening, assessment of existing solutions | Manual | Traceable through queries, classifications and ratings in `synthesis/` |
| Consolidation of LLooM concepts into the codebook, derivation of requirements from need domains | Manual | Traceable through `concept_assignment.csv` and `codebook_de.md`; not automated |
| Concept induction (LLooM), LLM coding, validation metrics, model comparison | Automated | Code in `code/`; runs on fictional example data |

Installation, configuration, execution, model parameters and technical details are documented in [`code/README.md`](code/README.md) and are not repeated here.

[`code/example_data/`](code/example_data/) contains a small fictional corpus with an example codebook, configuration and reference coding. It demonstrates the workflow offline with a mock LLM and verifies the code, but it does not reproduce the reported results. The original questions are not available, so the induction, the coding and the validation figures cannot be recomputed from this repository. Language model steps are also not fully deterministic, so a new run on comparable data would differ somewhat from the reported one (see `code/README.md`).

## Data Availability and Privacy

The corpus of 1,023 questions from 214 chat sessions is not published for data protection reasons. Question texts, question IDs and per-question codes are excluded.

| Material | Where |
|---|---|
| Original data | Not available |
| Aggregated results | Per-domain validation metrics in `prespective2/validation_results.csv` |
| Derived artifacts | LLooM concepts and criteria, concept assignment, codebook rules |
| Text fragments | None. The examples in the include rules of [`codebook_de.md`](prespective2/codebook_de.md) are paraphrases of question content, not verbatim fragments; the example questions used during consolidation are not reproduced |
| Synthetic data | Fictional questions in `code/example_data/` |

Perspective 1 and the synthesis rest on published literature. Their files contain paraphrased findings and no verbatim quotes.

## License

See [`LICENSE`](LICENSE).
