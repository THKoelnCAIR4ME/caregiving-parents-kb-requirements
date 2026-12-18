# LLooM run: minimum cluster size 20 (`lloom_c20_seeded`)

## 1. Metadata

- LLooM version: 0.8.2.1
- Model, distill: openai-gpt-oss-120b (model version reported by the API: none)
- Model, synthesize: openai-gpt-oss-120b (model version reported by the API: openai-gpt-oss-120b, openai/gpt-oss-120b)
- Model, score: openai-gpt-oss-120b (model version reported by the API: none)
- Embedding model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Seed term (variant main): "knowledge domain an expert advisory service would need to answer the question"
- Parameters: `filter_n_quotes` = 1, `summ_n_bullets` = 1, `synth_n_concepts` = 5 (source: `auto_suggest_parameters`)
- Session context: none
- Clustering: minimum cluster size = 20; UMAP `random_state` = 20261128; 14 clusters, 395 outlier bullets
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
- Total runtime of this run: 67.4 s
- Calls in total: 940, finally failed: 0 (0.00%)

| Operator | Calls | Retries | Failed | Tokens in | Tokens out |
|---|---|---|---|---|---|
| synthesize | 17 | 0 | 0 | 31,369 | 16,763 |
| distill (reused from the main run) | 923 | 224 | 0 | 180,164 | 139,815 |

Runtime per LLooM step (as counted by LLooM):

- Distill, summarize: 5,529.6 s
- Cluster: 3.6 s
- Synthesize: 27.1 s
- Review, remove: 2.2 s
- Review, merge: 34.4 s

## 3. Concepts

Concepts before LLooM's automatic review: 75; after: 60.

| ID | Name | Criterion |
|---|---|---|
| C20-L01 | Care Grade Eligibility | Does the text inquire about the criteria or eligibility for a specific German Pflegegrad or related care level? |
| C20-L02 | Allowed Uses & Billing | Does the query concern which services or costs (e.g., childcare, kindergarten) can be billed to a personal budget? |
| C20-L03 | Entlastungsbetrag Details | Does the text ask about the amount, eligibility, or permissible uses of the Entlastungsbetrag (relief contribution) within the German long‑term care system? |
| C20-L04 | Verhinderungspflege Process | Is the query about the definition, eligibility criteria, application steps, billing procedure, or monetary limits for Verhinderungspflege? |
| C20-L05 | Pflegegeld Information | Does the example concern the definition, eligibility, amount, timing, or upcoming regulatory changes of Pflegegeld? |
| C20-L06 | Pflegegrad Benefits | Is the question related to benefits, criteria, differences, or review intervals for specific Pflegegrad levels? |
| C20-L07 | Pflegeunterstützungsgeld & Pflegesachleistungen | Does the text inquire about the purpose, calculation, eligibility, or application process for Pflegeunterstützungsgeld or Pflegesachleistungen? |
| C20-L08 | Eligibility for Kindergarten Aid | Does the query ask whether a child qualifies for or is entitled to kindergarten assistance or special education support? |
| C20-L09 | Alternative Arrangements | Does the question involve alternatives or options when regular school/kindergarten services are unavailable, such as staff absence or school cancellation? |
| C20-L10 | Form and Application Retrieval | Is the user asking how to locate, obtain, or correctly complete a specific form or application? |
| C20-L11 | Eligibility & Availability | Is the query focused on whether a particular assistance service is available, who is eligible for it, or why it may be unavailable? |
| C20-L12 | Application Procedure | Does the user ask how to apply for, request, or obtain an assistance service or assistive device, including required steps or documentation? |
| C20-L13 | Assistive Definition | Does the inquiry seek a definition, classification, or qualification of a tool, device, or type of assistance (e.g., what counts as an assistive device)? |
| C20-L14 | Eligibility Criteria | Does the text specify who qualifies for caregiver or family care leave (e.g., registration, relationship, employment status)? |
| C20-L15 | Application Procedure | Does the text describe the steps, forms, or deadlines required to apply for family care or caregiver leave? |
| C20-L16 | Employment Protection | Does the text address employee rights, employer obligations, or termination protections related to caregiving leave? |
| C20-L17 | Eligibility Criteria | Does the query ask whether a person qualifies for child sick leave or extra child sick days under specific conditions such as disability, civil service status, or child’s age? |
| C20-L18 | Number of Days | Is the question about how many child sick leave days are permitted, how they are counted, or the total entitlement per calendar year? |
| C20-L19 | Exhausted Leave Options | Does the inquiry seek alternatives or consequences after all allocated child sick leave days have been used (e.g., unpaid leave, other benefits, risk of termination)? |
| C20-L20 | Special Additional Leave | Is the question about special or supplemental leave types related to a child’s illness, such as intensive‑therapy leave, hospital accompaniment, or converting leave to vacation credit? |
| C20-L21 | Care Service Coverage | Does the query ask whether health or care insurance covers a specific medical or caregiving service (e.g., intensive therapy, home intensive care, long‑term care)? |
| C20-L22 | Private vs Statutory Status | Is the text asking about the type of insurance (private vs statutory) held by an individual or family member and the resulting rights or obligations? |
| C20-L23 | Financial Contribution Responsibility | Is the inquiry about who must pay insurance contributions or how to maintain coverage when income changes (e.g., reduced income, self‑employment)? |
| C20-L24 | Specific Benefit Eligibility | Does the example ask whether a particular insurance benefit or financial aid (e.g., replacement care, care‑insurance benefits) is available to the requester? |
| C20-L25 | Tax Exemption Rules | Does the inquiry concern tax exemption, tax‑free status, or tax‑related amounts for care‑related payments or substitute caregiver fees? |
| C20-L26 | Allowance Reduction/Offset | Is the user asking about possible reductions, offsets, or deductions from the care allowance caused by other benefits or earnings? |
| C20-L27 | Application & Claim Process | Does the question involve the procedural steps for applying, increasing, or retroactively claiming a care allowance or related benefit? |
| C20-L28 | Reduced Hours Compensation | Does the question ask whether a person can keep the same income or receive financial compensation when working fewer hours? |
| C20-L29 | Caregiver Work Hour Limits | Is the inquiry about the maximum number of work hours a caregiver may work, often linked to a specific Pflegegrad or care level? |
| C20-L30 | Pflegegrad Care Hours Requirement | Is the question focused on how many weekly care hours are required for a given Pflegegrad or care level? |
| C20-L31 | Rights When Provider Underdelivers | Does the user ask about legal rights or remedies when a care provider fails to deliver the agreed‑upon hours or when the caregiver needs to adjust work for caregiving? |
| C20-L32 | Care Level Eligibility | Does the text inquire about how to determine or assess a child's eligibility for a specific care level? |
| C20-L33 | Benefit Entitlements | Is the question about the rights, payments, or compensations a child receives at a given care level? |
| C20-L34 | Procedural Requirements | Does the text describe required procedures, such as medical assessments or filing specific requests, for child care services? |
| C20-L35 | Disability Care Services | Does the example request information about care, leisure, or travel services for a disabled child? |
| C20-L36 | Medical Condition Guidance | Is the user seeking medical advice, risk information, or therapy recommendations for a specific child health condition? |
| C20-L37 | Educational Support & Accommodations | Does the question pertain to school or kindergarten support, accommodations, or eligibility for a disabled child? |
| C20-L38 | Provider Institution Locator | Is the user looking to locate a specific institution, clinic, or professional that serves disabled children? |
| C20-L39 | Special Employment Situations | Does the text discuss atypical employment scenarios such as hiring foster parents, clubs, or conflicting job offers related to caregiving? |
| C20-L40 | Single Parent Support | Does the text describe support options specifically for single parents or single mothers who are caregivers? |
| C20-L41 | Ill Child Caregiver | Is the focus on assistance for caregivers (especially mothers) caring for a child with an illness or disability? |
| C20-L42 | Financial Aid for Caregivers | Is the content about financial assistance, alternative funding, or monetary aid for caregiving parents? |
| C20-L43 | Application Process | Is the user asking how to apply for a care‑related benefit or personal budget, including required steps and documents? |
| C20-L44 | Service Application | Does the query seek the steps to request or apply for a specific support service? |
| C20-L45 | Eligibility Determination | Does the user want to know whether a person or situation meets the criteria for a particular benefit or service? |
| C20-L46 | Eligibility Criteria | Is the question about who qualifies for a benefit, service, or leave, covering income, relationship, or other requirements? |
| C20-L47 | Financial Details | Is the inquiry about monetary amounts, billing, or compensation related to care benefits or services? |
| C20-L48 | Service Limits | Is the user asking about allowed duration, frequency, or hourly limits for a care service or leave? |
| C20-L49 | Provider Contact | Does the user need information on where to find or contact the provider of a care or support service? |
| C20-L50 | Appeal Process | Is the user requesting step‑by‑step instructions to file an objection, appeal, or similar legal request? |
| C20-L51 | Timing Inquiry | Is the question about deadlines, timing, or when to submit an application or take action? |
| C20-L52 | Definition Clarification | Is the user asking for a definition or explanation of a specific term or concept? |
| C20-L53 | Legal Basis | Does the query seek the legal grounds or regulations governing a benefit or service? |
| C20-L54 | Funding Eligibility | Is the user asking whether a person or project qualifies for financial support or funding? |
| C20-L55 | Budget Calculation | Does the question involve how to determine the monetary amount of a personal budget or care funding? |
| C20-L56 | Employer Requirements | Is the inquiry about what an employer must approve or provide regarding leave, reduced hours, or caregiver rights? |
| C20-L57 | Respite Care | Does the user ask about temporary or special types of care leave, such as respite or substitute care? |
| C20-L58 | Emotional Support | Is the query about counseling, mental‑health, or burnout assistance for caregivers? |
| C20-L59 | Access Services | Is the user seeking information on transportation or access provisions for attending childcare or school? |
| C20-L60 | Work‑Life Balance | Does the question involve balancing paid work with caregiving responsibilities and employer flexibility? |
