# Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance

| Field | Value |
|---|---|
| Key | `Bansal2021` |
| Authors | G. Bansal, T. Wu, J. Zhou, R. Fok, B. Nushi, E. Kamar, M. T. Ribeiro, D. S. Weld |
| Venue | CHI 2021 |
| Rank | A* (CORE conference ranking, not re-checked this session) |
| Citations | 1682 (OpenAlex, 2026-12-11) |
| Section | 2.3.1 (also 2.2, 2.4) |
| Tier | 1 |

## Contribution

A large-scale test of AI explanations in the regime where complementarity is actually
possible: AI accuracy deliberately matched to human accuracy (1626 MTurk participants,
three tasks). Showed that the field's positive explanation results were all obtained where
the AI alone beat the team, and that in the complementary zone explanations add nothing
over a bare confidence display — while measurably increasing acceptance of *wrong*
recommendations.

## Relevance

| Construct match | Verification-as-cost | Code/LLM context | Experimental method | Education relevance | Total |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 4 | 4 | 0 | 5 | 0 | /20 |

**Verdict:** HIGH

Grounding for §2.3.1's null result on explanations and the pivot to execution-based
verification (serves RQ1's choice of intervention); the confidence-threshold findings and
"speed, accuracy, and independence" tension feed RQ2's framing (pp. 8, 12, 14). Not CRITICAL:
no code domain, no LLM, no human-confidence gating — the thesis extends rather than reuses it.

## Method and validation

- **Type:** controlled experiment (between-subject, randomized conditions)
- **Validation:** large-N user studies with significance tests (t-tests, Bonferroni); pilot studies informed final conditions
- **Subjects or dataset:** 1626 MTurk workers total (Beer 566, Amzbook 552, LSAT 508); ~100 per condition per dataset; RoBERTa classifiers (sentiment; ReClor-tuned for LSAT), LIME explanations, isotonic-calibrated confidence, AI accuracy fixed ≈84%/65% ≈ human
- **Metrics:** end-to-end team decision accuracy (complementarity vs max(human, AI)); human–AI agreement; Likert usefulness; qualitative collaboration codes
- **Evidence:** strong for the stated scope (single crowdworker population, short text/QA tasks); the paper's own limitations section names the rest

## Findings

| Finding | Value or detail |
|---|---|
| Team(Conf) baseline is already complementary | Beer μ=0.89±0.05 vs AI 0.84, human 0.82±0.09; gains over unassisted +2.2% (Amzbook), +20.1% (LSAT) (p. 7) |
| Explanations ≈ confidence-only | No significant difference, all tasks (p=.24/.22/.64 Top-1 vs Conf) (p. 7) |
| Explanations polarize by AI correctness | Better when AI correct, worse when AI wrong (Beer, LSAT) (p. 8, Fig 4B) |
| Adaptive (AI-confidence-gated) explanations | Reduced agreement on low-confidence items but no final accuracy gain (p=.31/.28/.87 vs Conf) (pp. 7-9) |
| Users invent private confidence thresholds | 22% self-reported using confidence (p. 11); of them 27% with explicit cutoffs ≈83-90 (p. 12) |
| Verification effort scales with task difficulty | Only 2% of LSAT users validated explanations vs 17% on sentiment (p. 12) |
| Perceived ≠ actual usefulness | Adaptive-Expert rated most useful (70% vs 57% Conf on Beer) with no performance gain (p. 10) |
| Prior-work baseline is non-complementary | Table 1: in all surveyed studies AI solo > best team (p. 4) |

## Quotes

> "explanations increased the chance that humans will accept the AI's recommendation,
> regardless of its correctness" (p. 1)

> "explaining the top prediction lead to better accuracy when the AI recommendation
> was correct but worse when the AI was incorrect" (p. 8)

> "explanations increased blind trust rather than appropriate reliance on AI" (p. 13)

> "there is a strong tension between the competing objectives of speed, accuracy, and
> independence" (p. 14)

## Limitations and threats

Authors admit (pp. 12-13): accuracy-only metric; crowd tasks may not generalize to
expert/high-stakes settings; user expertise unexplored (they recommend within-subject
designs); two presentation styles only (pp. 12-13); subjective ratings post-hoc,
unregistered (footnote 9, p. 10).
Unstated: pre-LLM models (RoBERTa + LIME) — transfer to LLM recommendations assumed, not
shown; confidence was calibrated by design, unlike live LLM output; between-subject design
limits per-user effort comparisons; tasks are single-step judgments, not multi-step
work like programming. The gap between "AI-confidence gating" (theirs, ineffective) and
"human-confidence gating" (thesis) is exactly their unexplored 13%/truth-default finding —
worth an explicit contrast in 2.3.3.

## Takeaway

Cite as the empirical anchor of §2.3.1 and avoid its move: do not promise calibration from
information-only interventions; adopt their split-by-correctness analysis and complementarity
framing for RQ1, and their speed–accuracy–independence tension as RQ2's motivation.

## Snowball

**Backward:** `Bucinca2021`, `Kocielnik2019`, `Wang2019` (already in bib); Green & Chen 2019
(CSCW, loan defaults, Update/Feedback conditions), Feng & Graber 2019 (Quiz Bowl),
Jeter et al. 2020 (deceptive reviews) — verification candidates for 2.3.1/2.4.
**Forward:** not yet checked (OpenAlex cited-by list, TODO phase 4).
