# Synthesis: Legend

This folder documents the comparison in Section 6 of the paper: the own literature search, the classification of the studies found, and the existing solutions in Germany.

| File | Content | Rows |
|---|---|---|
| `source_flow.md` | How reviews, own search and literature systems relate | - |
| `searches.csv` | Searches with query strings and the studies they yielded, by class | 9 |
| `screening_studies.csv` | Studies from the own search, classified by population and concept | 30 |
| `existing_solutions.csv` | Existing solutions in Germany from the CAIR4ME overview, with their assessment | 11 |

The semantic technology categories of the literature systems are given in Table 6 of the paper.

## searches.csv

- `database`, `fields`, `filter`: where and in which fields the query was run. All searches cover publications from 2015 onwards.
- `block_semantic_technologies`, `block_caregivers`, `block_children_parents`: whether the query contains a block of terms on semantic technologies, on caregivers, and on children or parents. VEN-1 restricts the search to the ESWC and ISWC proceedings instead of using a semantic technology block, and SCO-2 restricts it to Lecture Notes in Computer Science.
- `search_date`: date of the search as recorded.
- `query`: the query string as run, with line breaks collapsed into spaces.
- `n_parents_with_st` to `n_no_context_without_st`: studies retained per class (see population and concept below). Each study is counted under one search only.
- `n_total`: studies retained per search (30 in total).

## screening_studies.csv

Studies were classified from titles and abstracts and checked against the full text if used in the comparison or in related work.

### Population and concept

Following the population and concept elements of the PCC framework:

- `population`:
  - **parents**: parents of a child with a health condition or disability use or are addressed by the system
  - **other informal caregivers**: other informal caregivers use the system
  - **no informal care context**: all other studies. Parents or relatives who only receive professional advice count as having no informal care context.
- `semantic_technologies`: **yes** if explicit, named knowledge (terms, entities, typed relations, classes, rules) is used symbolically, that is, selected, queried, derived or validated. In detail:
  - an explicit knowledge graph with a symbolic selection step counts, even if graph neural networks or embeddings process it afterwards; a graph used only inside a model does not
  - hybrid retrieval counts if it accesses entities and relations, but not if it retrieves only by vector similarity
  - an ontology or vocabulary used only for annotation or preprocessing does not count
  - a knowledge graph or ontology described only conceptually counts (coverage is then at most "conceptual only")
  - rules used only for game, dialogue or system states do not count, nor does semantic interoperability mentioned only as a vision

### Fit

For studies on parents, `M1_parents`, `M2_children`, `M3_needs` and `fit` follow the definitions of Perspective 1 (`perspective1/legend.md`), with the values met, partly met, not met and not reported. A system addressing several user groups, parents among them, has M1 partly met. Fit is high if M1 to M3 are met, medium if exactly one feature is partly met or not reported, none is not met and M3 is at least partly met, and low otherwise.


## existing_solutions.csv

Existing solutions come from an overview compiled earlier in the CAIR4ME project. The first author and a colleague from user experience design assessed them in a shared matrix, using the solutions themselves where accessible and otherwise their public documentation.

- `examined`: **yes** for solutions whose target group is caregiving parents or informal caregivers. Solutions for other target groups were not examined further (`exclusion_reason`).
- `status`: available (free or paid), pilot, or not available.
- `technical_approach`: dominant approach according to the sources:
  - **curated content**: editorially maintained texts, videos or directories, accessed via navigation, search or filters
  - **rule-based**: fixed rules map user input to content (e.g. a decision tree), without an ontology
  - **digital intervention**: a simple application that presents structured knowledge
  - **hybrid**: several approaches of equal weight
- `entitlements_R01_R04`: whether the solution shows which benefits, support and entitlements exist and how to obtain them (yes, partly, no, not documented).
- Knowledge base columns `responsibilities_services_R05_R07_R12`, `source_per_content_R08`, `lay_professional_terms_R09` and `experiential_vs_professional_R11`:
  - **yes**: documented as structured data, rules or ontology
  - **partly**: present only as content (text, video)
  - **no**: absence observed
  - **not documented**: no information found
- `explicit_semantics`: **yes** if a vocabulary, ontology or data graph (ST-1, ST-2 or ST-4) is documented; **partly** if only light structure without formal semantics is documented, such as tags, metadata or filters.
- `requirements_addressed`: requirements whose content is visible in the user interface or the public documentation, as reported in the paper.
- `documented_representation`: how the knowledge is represented, as far as documented.
- `access_date`: date on which the solution or its documentation was accessed.

The assessment reports only what is observable or documented. Structured representations behind the user interface cannot be ruled out.
