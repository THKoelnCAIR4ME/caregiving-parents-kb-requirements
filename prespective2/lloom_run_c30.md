# LLooM run: minimum cluster size 30 (`lloom_c30_seeded`)

## 1. Metadata

- LLooM version: 0.8.2.1
- Model, distill: openai-gpt-oss-120b (model version reported by the API: none)
- Model, synthesize: openai-gpt-oss-120b (model version reported by the API: openai-gpt-oss-120b, openai/gpt-oss-120b)
- Model, score: openai-gpt-oss-120b (model version reported by the API: none)
- Embedding model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Seed term (variant main): "knowledge domain an expert advisory service would need to answer the question"
- Parameters: `filter_n_quotes` = 1, `summ_n_bullets` = 1, `synth_n_concepts` = 5 (source: `auto_suggest_parameters`)
- Session context: none
- Clustering: minimum cluster size = 30; UMAP `random_state` = 20261128; 6 clusters, 502 outlier bullets
- Random seed: 20261128
- SHA-256 of input file: 93cc5fe5cb098af345ac144eaf86e87dd3f43d8e45074cce6da20a8fc13ec1a3
- SHA-256 of prepared data: a9db52cf6ef5dda71310d0ca9381347b92ce93db64a9447b823dc7ccc07d2a0a
- Questions per filtering step:
  - raw: 1,023 (question IDs generated in file order)
  - after removing empty questions: 1,023
  - after removing exact duplicates (text and context): 1,023
  - after excluding the validation sample: 923
  - excluded validation questions: 100
- Validation sample: fixed sample of 100 questions, drawn once with seed 20261128 and reused (SHA-256 of question IDs: e20cb046d3e979f82700e4aef0aa0ce58a7be6bd7ba107be858e8afa749ca687)

## 2. Technical details

- **Distill reused:** The distill step (summaries of the questions) was run once in the main run and reused here. Its total runtime was 5,807.2 s (model version reported by the API: openai-gpt-oss-120b, openai/gpt-oss-120b). The figures below include these calls.
- Total runtime of this run: 31.0 s
- Calls in total: 932, finally failed: 0 (0.00%)

| Operator | Calls | Retries | Failed | Tokens in | Tokens out |
|---|---|---|---|---|---|
| synthesize | 9 | 0 | 0 | 26,166 | 7,366 |
| distill (reused from the main run) | 923 | 224 | 0 | 180,164 | 139,815 |

Runtime per LLooM step (as counted by LLooM):

- Distill, summarize: 5,529.6 s
- Cluster: 3.5 s
- Synthesize: 15.6 s
- Review, remove: 1.6 s
- Review, merge: 10.2 s

## 3. Concepts

Concepts before LLooM's automatic review: 35; after: 29.

| ID | Name | Criterion |
|---|---|---|
| C30-L01 | Care Level Eligibility | Does the query involve criteria, application steps, upgrades, downgrades, or diagnosis requirements for obtaining or changing a German Pflegegrad (care level)? |
| C30-L02 | Substitute Care Arrangements | Is the user asking about finding, applying for, or compensating a temporary/substitute caregiver (Verhinderungspflege) and related procedures? |
| C30-L03 | Personal Budget Guidance | Does the question pertain to the definition, eligibility, application process, or permissible uses of a German "Persönliches Budget" (personal care budget)? |
| C30-L04 | School Integration Support | Does the example ask about school or kindergarten integration assistance (e.g., I‑Kraft, integration helpers, inclusion criteria) for children with care needs? |
| C30-L05 | Regional / Contact Info | Does the text ask for region‑specific rules, local contacts, or location‑based information related to German care services? |
| C30-L06 | Objection Filing Guidance | Does the text ask for how to file, draft, or meet deadlines for a legal objection or appeal? |
| C30-L07 | Statement Validity Assessment | Does the example involve evaluating whether a statement is correct, false, nonsense, or inaccurate? |
| C30-L08 | Justification & Reasoning Request | Does the text ask for underlying reasons, justification, or additional explanations for a legal situation? |
| C30-L09 | Extra Child Sick Days | Does the query ask whether the employee is eligible for additional child sick leave days (e.g., due to disability, civil‑service status, or other special circumstances)? |
| C30-L10 | Post‑Exhaustion Options | Is the user seeking alternative leave options after the regular child sick‑leave allowance has been fully used? |
| C30-L11 | Medical Appointment Leave | Is the inquiry about taking leave to attend a child's medical appointment, therapy, or hospital stay? |
| C30-L12 | Legal Entitlement Rules | Does the example request information on the statutory rules governing child sick leave (e.g., number of days per year, age limits, legal entitlement)? |
| C30-L13 | Provider Discovery | Does the text ask how to find, locate, or identify organizations, vendors, or groups that offer a specific assistance service? |
| C30-L14 | Application Procedure | Is the user seeking guidance on the steps, forms, or processes required to apply for or request assistance? |
| C30-L15 | Caregiver Leave Eligibility | Does the text inquire about eligibility, entitlement, or legal existence of family or caregiver leave? |
| C30-L16 | Work Hours Adjustment | Is the text about reducing, limiting, or arranging work hours (part‑time, weekly limits) for caregiving purposes? |
| C30-L17 | Financial & Social Benefits | Does the text request information on financial aid, social assistance, or benefit eligibility for caregivers? |
| C30-L18 | Childcare Support Services | Is the text seeking guidance on childcare, respite care, or other support services for children with special needs? |
| C30-L19 | Respite Eligibility | Is the query asking whether a person qualifies for or can receive respite or short‑term care benefits? |
| C30-L20 | Application Process | Is the user seeking instructions on how to apply, claim, or request a care‑related benefit? |
| C30-L21 | Billing Reimbursement | Does the example involve questions about billing, cost reimbursement, payer responsibility, or tax exemption for care services? |
| C30-L22 | Application Process | Explain the steps, forms, and required documents to apply for a German care benefit or service. |
| C30-L23 | Eligibility Determination | Determine whether a person meets the criteria to receive a specific German care benefit or assistance. |
| C30-L24 | Financial Support Overview | Describe the types of financial support, compensation, and funding sources available for German care services. |
| C30-L25 | Benefit Amount Details | Provide the monetary amounts, ceilings, and limits associated with a particular German care benefit. |
| C30-L26 | Benefit Definition & Type | Define the care‑related term and identify which specific benefit or service category it belongs to. |
| C30-L27 | Urgent Application Process | Outline the expedited procedure and deadlines for submitting an urgent care benefit application. |
| C30-L28 | Employer Responsibilities | Detail the obligations, rights, and protections of employers regarding employee care leave and related benefits. |
| C30-L29 | Legal Framework | Identify the applicable legal provisions and how they interact with other regulations for the requested care benefit. |
