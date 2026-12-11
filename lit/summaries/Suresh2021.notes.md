# Suresh2021 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Suresh2021.md` (9 pp EAAMO '21 layout; body pp. 1-7, refs pp. 7-9). NOT cited in chapter 2 — read per queue as foundational material (it sits in the BibTeX-only foundational part of status.md).

## Paper

- p.1 — Suresh/Guttag (MIT CSAIL + U Toronto). "A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle". EAAMO '21, 9 pages, DOI 10.1145/3465416.3483305, arXiv 1901.10002v5. Framework paper, no experiment.
- p.1 — Abstract: seven distinct potential sources of downstream harm spanning data collection, development, deployment; goal = precise communication + application-grounded mitigation.
- p.2 — Harm types adopted from Barocas et al.: allocative (resources withheld) vs representational (stereotype/reinforcement).

## The seven sources (§3, pp. 4-6)

- 3.1 Historical — world as-it-is produces harmful models even with perfect measurement (word embeddings encode era stereotypes).
- 3.2 Representation — development sample under-represents the use population; ImageNet example: approximately 45% of images taken in the United States, only 1% and 2.1% from China and India respectively; classifiers trained on it degrade on images from under-sampled countries (p. 4).
- 3.3 Measurement — proxy vs construct: "arrest" measured for "crime" differentially mismeasured in COMPAS; higher false positive rate for black defendants; measurement accuracy varies across groups (diagnosis proxies).
- 3.4 Aggregation — one-size-fits-all model where groups need different mappings (Chicago gang-affiliation NLP needs community annotators).
- 3.5 Learning — modeling choices amplify disparities (differentially-private training suppresses underrepresented data's influence; pruning amplifies gaps).
- 3.6 Evaluation — BENCHMARK data not representing the use population; aggregate metrics hide subgroup underperformance; "Just looking on one type of metric" n.s. — cite in words; Buolamwini & Gebru: images of dark-skinned women are only 7.4% and 4.4% of the Adience and IJB-A benchmarks, so benchmarking failed to penalize underperformance (p. 6).
- 3.7 Deployment — mismatch between intended and actual use ("framing trap", Selbst et al.); systems evaluated "as if fully autonomous" while operating in sociotechnical systems; "Despite good performance in isolation, they may end up causing harmful consequences because of phenomena such as automation or confirmation bias" (verbatim p. 6); risk-assessment tools used off-label for sentencing.

## Formalization (§4, p. 7)

- Pipeline as transformations: constructs X,Y → proxies X′,Y′ via r,t; sampling s; f_actual learned on proxies ≠ f_ideal on constructs; evaluation k on benchmark data from possibly different process A_eval; deployment function h maps (model, input, context) to the final real-world decision d — h is humans and institutions, usually unmodeled.
- Mitigations analyzed by which pipeline function they adjust; deliberately NO checklist/table: "to avoid implying that there is a comprehensive or generalizable set of solutions" (p. 7); framework includes "when harm can be mitigated versus when it is better not to deploy a system at all" (p. 7).
- Deployment-bias mitigation named explicitly: "systems that help users balance their faith in model predictions with other information and judgements" (p. 7) — i.e., calibrated reliance interfaces; the thesis's gate is one such mechanism.

## For this thesis (honest placement — NOT cited in Chapter 2)

- Evaluation bias (§3.6) is the harm-framing sibling of Liu2023EvalPlus's insufficient-tests argument: weak/unrepresentative benchmark + aggregate pass metric = false confidence. If Lidia cites it anywhere, the natural home is chapter 3 (benchmark validation caveats, O3), not the reliance chapter.
- Deployment bias (§3.7) names automation/confirmation bias as deployment-time harm and puts the fix in human-AI decision interfaces — a citable ethical frame for chapter 1's motivation (verification as harm mitigation, not feature).
- The h-function formalization (final decision made by humans, unmodeled) is a compact citation for "why study the human side of the pipeline" (p. 7).
- Do NOT use: any quantitative claim; it is a position framework. Only its taxonomy and §3.6/§3.7 sentences are thesis-adjacent.

## Relevance scoring

construct 1 (only §3.7 touches reliance), verif-cost 0, code/LLM 0 (pre-LLM ML pipeline), method 1 (framework paper), education 0 = 2/20 LOW. Verdict: not cited in Chapter 2; use TBD — candidates: chapter 1 motivation frame, chapter 3 benchmark-bias caveat.

## Snowball

- In bib already: none needed. Candidates to verify before citing: Selbst et al. framing trap FAccT 2019; Buolamwini & Gebru FAccT 2018; Barocas et al. 2017 allocative/representational; Jacovi et al. FAccT 2021 trust formalization [28].
