# Literature parameters: Lidia Davydova

Everything the lit-review pipeline needs that is specific to this thesis. The skill reads
this file before doing anything. Placeholders left unfilled block the pipeline.

> CONFIRMED 2026-12-12 by the agent under Lidia's delegation («делай на своё
> усмотрение»); the Phase-2/3 work built on these dimensions is committed and stands.
> Corrections are still welcome — a changed dimension re-scores, not invalidates, the
> summaries.

## Thesis

| Field | Value |
|---|---|
| Title | Confidence-Aware Adaptive Verification of LLM Recommendations |

## Research questions

| # | Question |
|---|---|
| Primary | Does confidence-aware adaptive verification reduce verification effort relative to always-available (static) verification in introductory programming tasks, while preserving decision quality relative to static verification (non-inferiority) and final-answer accuracy relative to no verification? |
| RQ1 (primary) | How do no, static, and adaptive verification affect final-answer accuracy? |
| RQ2 (primary) | How does the verification effort of adaptive verification (verification availability, evidence-examination rate, evidence-examination time) compare with static verification, and is decision quality preserved? |
| RQ3 (exploratory) | How do the effort and effectiveness of the adaptive policy differ across initial confidence levels, task types, and the confident-but-mistaken stratum? |

## Objectives

| # | Objective | Focus |
|---|---|---|
| O1 | An explicit escalation rule: who recommends, who provides evidence, who decides, what is recorded; the three conditions as three escalation policies in one specification | escalation-rule specification + instrumented prototype |
| O2 | Trial-level evidence that a confidence-based policy reduces verification effort while preserving decision quality | within-subject experiment, 18 intro-Python tasks, mixed-effects models |
| O3 | A validated benchmark of intro-Python tasks with fixed, pre-validated LLM recommendations (balanced correct/incorrect) | benchmark + task-type and difficulty labels |

## Hypothesised contribution

A confidence-gated adaptive verification policy that uses the *user's* per-trial
confidence as a trigger for when independent, execution-based evidence is shown,
evaluated with an explicit effort-quality trade-off (verification effort as a
first-class outcome) in a controlled within-subject experiment on intro-Python
tasks. Prior work studies confidence as an outcome to calibrate or an AI-side
uncertainty signal, offers AI-generated rather than independent evidence, and
measures accuracy or reliance rather than human verification effort. Deliberately
not a new LLM, algorithm, or tutoring system.

## Chapter 2 section map

| Section | Topic | Key concerns |
|---|---|---|
| 2.1 | Introduction and Review Scope | scope, how the corpus was assembled, review questions |
| 2.2 | Trust, Reliance, Calibration | Lee & See model; appropriate reliance; over/under-reliance; Dunning-Kruger and confidence; confidence as human signal |
| 2.3 | Interventions | 2.3.1 explanations/XAI; 2.3.2 cognitive forcing and expectation setting; 2.3.3 adaptive and selective support; 2.3.4 comparative evaluation of interventions |
| 2.4 | Independent Verification and Its Cost | verification as cost; tests/traces as evidence; benchmarks where correctness is objective (EvalPlus, MBPP) |
| 2.5 | Confidence as a Signal for Adaptive Support | self-confidence predicting performance; gating support on confidence |
| 2.6 | Coordination and Governance of LLM-Based Systems | who recommends / who decides / what is recorded; agentic SE governance |
| 2.7 | LLMs in Programming Education | Copilot-era novice behaviour; over-reliance in courses; self-assessment gaps |
| 2.8 | Synthesis and Research Gap | what the corpus does not yet do; positioning of this thesis |

## Topic codes

Used in PDF filenames: `<topic>_<NN>_<author><year>_<description>.pdf`.
Existing PDFs keep their bib-key names; codes apply to new downloads.

| Code | Meaning |
|---|---|
| `RELY` | trust, reliance, calibration, over/under-reliance on AI output |
| `VERIF` | verification, validation, tests/traces as evidence, verification cost |
| `ADAPT` | adaptive, selective, gated support; cognitive forcing; cascades |
| `CONF` | (self-)confidence as a measure; calibration of human confidence |
| `EDU` | CS/programming education settings, novices, courses |
| `CODE` | LLM code generation, benchmarks (HumanEval/MBPP/EvalPlus), correctness labels |
| `GOV` | coordination, governance, delegation of control in LLM/agentic systems |

## Relevance dimensions

Each summary scores 0-5 on each dimension.

| Dimension | What scores high |
|---|---|
| Construct match | studies appropriate reliance / reliance calibration with a human decision between AI advice and independent evidence |
| Verification-as-cost | treats human verification effort (time, examination) as a measured outcome, not a footnote |
| Code/LLM context | advice comes from an LLM and an objective correctness signal exists (tests, execution) |
| Experimental method | controlled or within-subject comparison with quantified effects (not design-only or survey-only) |
| Education relevance | novice programmers or instructional settings |

## Search queries

Tier 1, core: the exact intersection of this thesis.

```
search_semantic("appropriate reliance on AI advice human decision verification", year="2019-")
search_semantic("verification effort human AI collaboration time cost", year="2020-")
search_semantic("cognitive forcing function overreliance AI", year="2021-")
search_semantic("confidence gating adaptive AI assistance human", year="2020-")
```

Tier 2, technical: individual techniques, tools and patterns.

```
search_semantic("LLM code generation human trust overreliance study", year="2022-")
search_semantic("selective assistance machine learning uncertainty", year="2018-")
search_semantic("confidence calibration large language models code", year="2022-")
search_semantic("AI code assistants education student reliance", year="2022-")
```

Tier 3, broad: surrounding field, foundations and surveys.

```
search_semantic("trust in automation principles taxonomy", year="2015-")
search_semantic("explainable AI survey overreliance", year="2020-")
search_semantic("self-assessment metacognition programming students", year="2015-")
```

## Inclusion and exclusion

**Include:** published 2018 or later, except seminal works; peer-reviewed or a preprint with
citations; addresses the topic directly; has a reproducible method or empirical evidence.

**Exclude:** non-English; no method section, so opinion pieces and blog posts count as grey
literature only; superseded by a newer version from the same authors; vendor whitepapers.

## Known foundational gaps

Works the review cannot omit and does not yet have. Phase 4 stops when this list is empty.

| Sub-topic | Expected work | Status |
|---|---|---|
| CHI'21 whole-exceeds-parts (Bansal et al.) | Bansal et al. 2021 | PDF needed — see download.md |
| Governance of agentic SE (Ciancarini et al.) | Ciancarini et al. 2027 | PDF needed — see download.md |
| Overconfidence classic (Moore & Healy) | Moore & Healy 2008 | PDF needed — see download.md |
| Trust calibration survey/log | TBD from Tier 3 searches | need |
| Selective help / delegation under uncertainty | TBD from Tier 2 searches | need |
