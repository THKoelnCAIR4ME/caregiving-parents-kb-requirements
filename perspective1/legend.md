# Perspective 1: Legend

This folder documents how the requirements of Perspective 1 (Section 4 of the paper) were derived from three reviews on parents of children with health conditions. Each step can be traced through the IDs: requirement (R) -> characteristic (C) -> finding (F) -> study (P, T, M).

| File | Content | Rows |
|---|---|---|
| `studies.csv` | Primary studies underlying the reviews, rated for fit with the target group | 57 |
| `findings.csv` | Findings decomposed from the reviews' syntheses, with attributed studies and assigned characteristic or reason for exclusion | 129 |
| `characteristics.csv` | Characteristics of caregiving parents formed from the findings | 13 |
| `requirements.csv` | Requirements R-01 to R-12 with the characteristics and findings they rest on | 12 |

## Sources

| Prefix | Review | Studies included |
|---|---|---|
| P | Page et al. 2025, https://doi.org/10.1111/hex.70452 | 29 (the studies underlying the review's synthesis; the review includes 71 studies in total) |
| T | Treadgold et al. 2020, https://doi.org/10.1136/bmjopen-2020-042139 | 23 |
| M | Mörelius et al. 2021, https://doi.org/10.2196/31665 | 5 |

Study populations, settings and countries are taken as reported in the reviews. None of the studies was conducted in Germany. `ref_in_review` and `location_in_review` refer to the reference list and pages of the respective review.

Findings are paraphrased in English. The files contain no verbatim quotes from the reviews or the primary studies.

## Terms

- **Study**: a primary study as listed in a review.
- **Independent study**: studies on the same study population count once. `independent_study_id` gives the same ID to both (P-09), so the 57 studies correspond to 56 independent studies.
- **CMC**: children with medical complexity.

## studies.csv

### Features M1 to M3

Each study was rated against the paper's definition of caregiving parents, operationalised following the population element of the PCC framework. Features guaranteed by a review's inclusion criteria count as met.

| Feature | Definition | Values |
|---|---|---|
| M1 (`M1_parents`) | Caregivers are parents, including foster and adoptive parents | **met**: parents, foster or adoptive parents or legal guardians, or parents analysed separately; **partly met**: a lower share, or mixed participants without separate analysis; **not reported**: participants described only as caregivers |
| M2 (`M2_children`) | Care recipients are children or adolescents | **met**: upper age limit of 21 years or below, or paediatric care; for an open-ended age category with a lower bound below 18 (e.g. 14 and older), the setting decides; **partly met**: lower bound of 18 or above (e.g. 19 and older) or upper limit above 21; **not met**: adults only |
| M3 (`M3_needs`) | Needs exceed age-typical needs due to a disability, a developmental impairment or a chronic physical or mental health condition | **met**: a category implying lasting needs beyond age-typical needs (medical complexity, technology dependence, severe or multiple disability or a described lasting care effort; **partly met**: only a subgroup qualifies; **not met**: mild, acute or subacute conditions only; **not reported**: severity or care effort not described |

### Fit (`fit`)

- **high**: M1, M2 and M3 met
- **medium**: one feature partly met or not reported and the other two met, provided that M3 is at least partly met
- **low**: all other cases

Low-fit studies served as context only and do not count towards the support rule.

## findings.csv

- `location_in_review`: section or theme and page of the review's synthesis.
- `supporting_study_ids`: studies to which the review attributes the finding. **(quote only)** marks a study attributed only through a parent quote cited in the review, not through the review's text. Treadgold et al. attribute findings only per descriptive theme, so all findings of a theme share the same list of studies.
- `n_independent_studies`: number of independent studies among the supporting studies.
- `best_fit`: highest fit among the supporting studies.
- `countries`: countries of all supporting studies.
- `status` and `exclusion_reason`: 114 findings are included, and 15 were excluded before grouping:
  - **no attribution** (4): the review attributes the finding to no study
  - **author conclusion** (2): a conclusion of the review authors, not a reported finding
  - **programme effect** (9): effects of tested support programmes (all findings from Mörelius et al.), which describe the programme rather than the caregiving parents' situation
- `characteristic_id`: each included finding is assigned to exactly one characteristic, the one that matches its main subject.

## characteristics.csv

- `role`:
  - **knowledge-related**: describes knowledge that caregiving parents need, seek or must apply; only these characteristics yield requirements (C-06, C-08, C-09, C-11, C-13)
  - **context**: describes experiences or relationships with professionals; these can only supplement requirements
  - **not supported**: does not meet the support rule (C-12)
- `statement`: the characteristic as stated in Table 1 of the paper (knowledge-related characteristics only).
- `description`: a summary of the findings grouped under the characteristic (all characteristics).
- `n_independent_studies_high_medium`, `n_high_fit_studies`, `high_fit_study_ids`: counted over all supporting studies of the characteristic's findings, including quote-only attributions.
- `countries_high_medium`: countries of the supporting studies with high or medium fit.
- `findings_per_review`: number of findings per review.
- `support_rule_met`: **yes** if at least two independent studies, at least one of them of high fit, underpin the characteristic.

## requirements.csv

- `requirement`: each requirement reads "The knowledge base shall …", optionally followed by a purpose ("so that …"), and leaves open how the knowledge base is implemented.
- `kind`:
  - **representation**: which knowledge the knowledge base contains
  - **provenance**: where its content comes from
  - **vocabulary**: how terms are named and linked
  - **retrieval**: how content is retrieved for an information need
- `main_characteristic_ids`: knowledge-related characteristics on which the requirement rests. Every requirement rests on at least one.
- `main_finding_ids`: findings of these characteristics that carry the requirement.
- `supplementary_finding_ids`: findings from context characteristics or from C-12 that supplement the requirement but never carry it alone. They do not count towards the evidence figures.
- `n_independent_studies_high_medium`, `n_high_fit_studies`, `high_fit_study_ids`: counted over the main findings only, excluding quote-only attributions.
- `support_rule_met`: **yes** if the main findings meet the support rule of the characteristics.
- `evidence`: **well supported** if the main findings meet the support rule, the high-fit studies address the requirement's core, and no attribution was contradicted by the check against the original publications. Otherwise **limited**.
- `original_check`: findings from five selected studies (Boss et al. 2020, Dewan et al. 2023, Foster et al. 2022, Sherman et al. 2024, Alsem et al. 2017) were checked against the original publications. The column shows the result for the requirements that depend on these studies.
- `note`: short remarks on the evidence.
