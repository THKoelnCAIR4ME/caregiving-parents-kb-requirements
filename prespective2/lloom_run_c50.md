# LLooM run: minimum cluster size 50 (`lloom_c50_seeded`)

## 1. Metadata

- LLooM version: 0.8.2.1
- Model, distill: openai-gpt-oss-120b (model version reported by the API: none)
- Model, synthesize: openai-gpt-oss-120b (model version reported by the API: openai-gpt-oss-120b, openai/gpt-oss-120b)
- Model, score: openai-gpt-oss-120b (model version reported by the API: none)
- Embedding model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Seed term (variant main): "knowledge domain an expert advisory service would need to answer the question"
- Parameters: `filter_n_quotes` = 1, `summ_n_bullets` = 1, `synth_n_concepts` = 5 (source: `auto_suggest_parameters`)
- Session context: none
- Clustering: minimum cluster size = 50; UMAP `random_state` = 20261128; 3 clusters, 581 outlier bullets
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
- Total runtime of this run: 27.2 s
- Calls in total: 929, finally failed: 0 (0.00%)

| Operator | Calls | Retries | Failed | Tokens in | Tokens out |
|---|---|---|---|---|---|
| synthesize | 6 | 0 | 0 | 24,494 | 5,476 |
| distill (reused from the main run) | 923 | 224 | 0 | 180,164 | 139,815 |

Runtime per LLooM step (as counted by LLooM):

- Distill, summarize: 5,529.6 s
- Cluster: 3.5 s
- Synthesize: 15.0 s
- Review, remove: 1.1 s
- Review, merge: 7.6 s

## 3. Concepts

Concepts before LLooM's automatic review: 20; after: 16.

| ID | Name | Criterion |
|---|---|---|
| C50-L01 | Caregiver Relief Eligibility | Does the query concern eligibility, amount, or usage rules for the caregiver relief amount (Verhinderungspflege) or related financial support? |
| C50-L02 | Care Level Application | Is the question about applying for, obtaining, or understanding rights and benefits of a specific Pflegegrad (care level) for a child or adult? |
| C50-L03 | Personal Budget Guidance | Does the text inquire about applying for, calculating, or using a personal budget (Persönliches Budget) for care‑related expenses? |
| C50-L04 | Eligibility Criteria | Does the text specify who is eligible or the qualification requirements for receiving a particular German care benefit? |
| C50-L05 | Terminology Definitions | Is the text providing a definition, explanation, or distinction of a term related to the German care system (e.g., Verhinderungspflege, Entlastungsbetrag, Pflegezeit, Pflegegrad)? |
| C50-L06 | Regional Specifics | Does the text refer to region‑specific rules, locations, or contacts for German care benefits (e.g., Hesse, North Rhine‑Westphalia, Saxony)? |
| C50-L07 | Respite Care Eligibility | Does the user ask whether they or a caregiver qualify for respite or short‑term care services, including conditions or eligibility criteria? |
| C50-L08 | Legal Regulatory Issues | Does the question involve legal rights, regulations, or compliance matters such as allowance reductions, employer obligations, or statutory limits? |
| C50-L09 | Child Sick Leave Eligibility | Does the text ask whether a child qualifies for sick leave days, how many days are allowed, or if extra days can be granted (including for disabled children)? |
| C50-L10 | Financial Benefits & Funding | Does the text request information about financial aid, benefits, or funding sources for child care or related services? |
| C50-L11 | Specialized Care Access | Does the text seek locations, contacts, or availability of specialized medical or therapeutic services for children (e.g., palliative care, orthopaedic technicians)? |
| C50-L12 | Care Level / Pflegegrad Eligibility | Does the text inquire about qualifying for a specific care level, Pflegegrad, or disability classification for a child? |
| C50-L13 | Benefit Application | Is the user seeking the steps, forms, deadlines, or procedures to apply for or claim a German care‑related benefit? |
| C50-L14 | Benefit Amount | Does the text inquire about the monetary value, limits, or calculation method of a German care or respite benefit? |
| C50-L15 | Caregiver Employment | Is the question about employee rights, employer obligations, or work‑time adjustments for caregivers of sick or disabled persons? |
| C50-L16 | Service Access | Does the user want information on how to obtain, use, or identify the provider of a specific care assistance service? |
