# Suresh2021 — A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle

| Field | Value |
|-------|-------|
| Key | `Suresh2021` |
| Authors | Suresh, Harini and Guttag, John (per references.bib) |
| Venue | EAAMO '21 (ACM), 9 pages, pages 1-9, DOI 10.1145/3465416.3483305, arXiv 1901.10002v5 |
| Rank | Q1/Q2 ACM equity venue (not re-checked) |
| Citations | not indexed (OpenAlex empty for this DOI at check time, 2026-12-12) |
| Section | Not cited in Chapter 2; candidate for the introduction's motivation frame and the methodology's benchmark-bias caveat |
| Tier | 3 — skim-grade for this thesis; read in full anyway per queue |

## Contribution

A taxonomy of seven sources of downstream harm mapped to stages of the ML life cycle — historical, representation, measurement, aggregation, learning, evaluation, deployment — with a transformation-based formalization that ends in an explicit function for the real-world decision, made by humans and institutions and typically unmodeled (pp. 1, 4-7).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 1 | Only the deployment-bias passage touches reliance: automation/confirmation bias as deployment harm (p. 6) |
| Verification-as-cost | 0 | No treatment of verification effort |
| Code/LLM context | 0 | Pre-LLM general ML pipeline; no code domain |
| Experimental method | 1 | Position/framework paper, no study |
| Education relevance | 0 | None |

**2/20 — LOW.** Not cited in Chapter 2 and not a source for the reliance argument. Its two usable sentences are framing: evaluation bias (unrepresentative benchmarks plus aggregate metrics equal false confidence — the harm-framing sibling of the benchmark critique used in the methodology) and deployment bias (a decision aid evaluated in isolation is harmed into the world through the human in the loop). Held for the introduction's ethics frame and a methodology caveat; cited nowhere until Lidia decides.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Framework/position paper; taxonomy plus informal formalization (pp. 4-7) |
| Validation | Illustrated by published examples per source (COMPAS, ImageNet geodiversity, Gender Shades); no new experiment |
| Subjects | N/A |
| Metrics | N/A |
| Evidence | Secondary literature; deliberately offers no mitigation checklist (p. 7) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Seven distinct harm sources, stage-mapped | Each attacks a different pipeline function; wrong-target mitigations are analyzed as function adjustments (pp. 4-7) |
| Benchmark harm | Unrepresentative benchmark data plus aggregate metrics systematically hide subgroup failure (p. 6) |
| Deployment harm | Human-in-the-loop decisions (function h) are unmodeled; automation and confirmation bias convert good models into bad outcomes (p. 6) |
| Named mitigation class for deployment bias | Interfaces that help users balance faith in predictions against other information and judgement — a reliance-calibration interface, which the thesis's gate instantiates (p. 8) |

## Quotes

- "Despite good performance in isolation, they may end up causing harmful consequences because of phenomena such as automation or confirmation bias." (p. 6)
- "Mitigating deployment bias might involve systems that help users balance their faith in model predictions with other information and judgements." (p. 8)

## Limitations and threats

Authors' own: explicitly refuses a generalizable solution table (p. 7); framework is organizational, predictive claims not tested. For this thesis: pre-LLM framing — nothing about generated recommendations, per-trial verification or confidence; every figure in it is inherited from the cited examples, so only its taxonomy sentences are safe to cite.

## Takeaway

Keep as the ethics-and-benchmark framing citation, nothing more: it licenses reading the thesis's verification gate as deployment-bias mitigation (calibrating human faith with independent evidence) and the benchmark-validation work as evaluation-bias hygiene. Any load-bearing number belongs to the primary examples it cites, not to this paper.

## Snowball

- Backward (verify before citing): Selbst et al. 2019 framing trap; Buolamwini & Gebru 2018; Barocas et al. 2017 allocative/representational harms; Jacovi et al. 2021 trust formalization.
- Forward: not run (framework paper; OpenAlex count unavailable).
