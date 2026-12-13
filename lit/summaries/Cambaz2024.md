# Cambaz2024 — Use of AI-driven Code Generation Models in Teaching and Learning Programming: a Systematic Literature Review

| Field | Value |
|-------|-------|
| Key | `Cambaz2024` |
| Authors | Cambaz, Doga and Zhang, Xiaoling (Delft University of Technology) |
| Venue | SIGCSE '24 (55th ACM Technical Symposium, V. 1), DOI 10.1145/3626252.3630958 |
| Rank | A*/Q1 CS-education flagship (core ranking, not re-checked) |
| Citations | 153 (OpenAlex, 2026-12-12) |
| Section | The programming education section |
| Tier | 2 — key sections |

## Contribution

A Kitchenham-systematic review of twenty-one 2018-2023 papers on AI code-generation models in introductory programming: catalogues teaching/learning practices, model usage, quality indicators and four risk clusters — academic integrity, over-reliance, reliability, bias/licensing — and notes that the surveyed teaching-practice papers all recognize the necessity of manually reviewing AI-generated materials (pp. 2-4).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 1 | Synthesizes over-reliance reports but measures nothing itself (pp. 7-8) |
| Verification-as-cost | 2 | Verification appears as a taught skill and manual-review duty, never as measured effort (pp. 7, 9) |
| Code/LLM context | 5 | Entire corpus is code-generation models in programming courses (pp. 4-6) |
| Experimental method | 1 | Secondary source; single-reviewer bachelor-thesis review with threats admitted (pp. 9-10) |
| Education relevance | 5 | The education-context map for the review section (pp. 3-9) |

**14/20 — MEDIUM.** The synthesis anchor for the programming-education section: it establishes over-reliance as a named, recurring concern in the education literature (the Prather metacognitive-skills warning is the bridge to the confidence question) and its 'verification strategies' recommendation is exactly the unsolved mechanism the thesis operationalizes per trial. Cite as secondary synthesis; load-bearing numbers belong to their primaries.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Systematic literature review, Kitchenham-Charters guidelines; four RQs on practices, models, indicators, risks (pp. 2-3) |
| Validation | ACM DL, Scopus, Google Scholar; deduplicated pool screened to the eligible set per protocol (pp. 2-3); quality handled via the guidelines' checklists |
| Subjects | Twenty-one eligible papers, 2018-2023, English-only, preprint-heavy (pp. 3, 9-10) |
| Metrics | None (synthesis); quality indicator table from the corpus: sensibleness, novelty, topicality, readiness, executability, tests-passed, coverage (p. 8) |
| Evidence | Narrative tables per RQ; no meta-analysis, no effect sizes (pp. 4-9) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Manual review consensus | The papers in the teaching-practices table all recognize the necessity of manually reviewing AI-generated materials before instructional use (p. 4) |
| Over-reliance is a named risk | Flagged in eight of the twenty-one papers; Prather et al.'s metacognitive warning is the sharpest statement (p. 7) |
| Reliability is the core failure mode | Correct-at-first-glance outputs that miss the intended task; accurate-looking explanations accompany wrong results (p. 7) |
| Quality indicators are output-side only | Executability, tests-passed, coverage, explanation accuracy — nothing about learner verification behaviour (p. 8) |
| Recommended mitigation is curriculum-level | Teach critical evaluation, exploration, investigation and verification strategies — at the course level, not per decision (p. 7) |
| Assessment validity questioned | Undetectable AI assistance pushes the field toward process-based and new assessment formats (pp. 7-9) |

## Quotes

- "over-reliance on tools like Copilot could possibly worsen a novice's metacognitive programming skills and behaviors" (p. 7, quoting Prather et al.)
- "may seem correct at first glance but may not actually fulfill the intended task" (p. 7)
- "strategies for exploration, investigation, and verification" as the recommended mitigation (p. 7)

## Limitations and threats

Authors' own (pp. 9-10): the review was conducted by one person in nine weeks without CS-education or LLM expertise (supervisor co-authorship), English-only sources, preprint-heavy corpus, findings quickly dated by model turnover.

Not admitted by the authors: as a pure synthesis it cannot distinguish which reported effects survive contact with their own quality checklists — risk statements inherit the primary papers' designs unweighted, and 'manual review' is proposed without any evidence about review cost, attention or accuracy, which is precisely where novices are weakest. This is the opening: the thesis does not add another call to verify; it prices verification per trial and instruments it with execution, converting the section's competence consensus into a measurable policy.

## Takeaway

For chapter two the value is in the map: over-reliance is an established concern of the education literature, the agreed remedy is taught verification competence, and nobody has measured what verification actually costs beginners or when they invoke it — the Cambaz corpus is the evidence that the thesis's per-trial mechanism fills a real gap, while its own numbers must be cited through the primaries it synthesizes.

## Snowball

- Backward / primaries named in the corpus (cite directly for load-bearing numbers): Prather et al. on over-reliance and metacognition; Kazemitabaar et al. on Codex-assisted labs (already in bib); Sarsa et al. on grading; Finnie-Ansley et al. on Codex exam rank; Becker on IDE-suggestion skipping.
- Forward: OpenAlex citing list not yet run.
