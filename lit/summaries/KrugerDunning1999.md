# KrugerDunning1999 — Unskilled and Unaware of It

| Field | Value |
|-------|-------|
| Key | KrugerDunning1999 |
| Authors | Justin Kruger, David Dunning |
| Venue | JPSP 77(6), 1999, pp. 1121-1134 |
| Rank | Q1 (Scimago journal ranking, not re-checked) |
| Citations | 10391 (OpenAlex, 2026-12-11) |
| Section | Confidence-as-a-signal section; primary warrant for RQ3 |
| Tier | 1 — full summary |

## Contribution

Four experiments showing that poor performers in humor, grammar and logical-reasoning
tests are systematically unaware of their poor performance, because the skills needed for
competence are the same skills needed to recognize it: the incompetent "reach erroneous
conclusions and make unfortunate choices" while their "incompetence robs them of the
metacognitive ability to realize it" (p. 1) — and a training manipulation showing the
causal arrow runs through metacognitive skill.

## Relevance to this thesis

| Dimension | 0-5 | Reason |
|-----------|-----|--------|
| Construct match (appropriate reliance/calibration) | 5 | Self-confidence in one's own answers is the exact quantity the confidence gate reads; this paper shows the signal is structurally biased where competence is low |
| Verification as a cost | 1 | No cost/economics; but the failure-of-feedback analysis motivates external evidence |
| Code / LLM context | 0 | Grammar, jokes, Wason cards |
| Experimental method | 5 | Four experiments, randomized training manipulation, mediation analysis |
| Education relevance | 2 | Cornell undergraduates on academic skill tests; the feedback-failure argument is a student argument |

Total 13/20 — Verdict: HIGH. The load-bearing citation for the confident-but-mistaken
stratum: it predicts that self-rated confidence is least diagnostic on exactly the items
where verification would help most.

## Method and validation

| Field | Value |
|-------|-------|
| Type | Four experiments (correlational quartile contrasts + randomized training) |
| Validation | Objective tests with agreed criteria; raw-score estimates to separate self-error from peer-error (p. 4); Study 3 phase 2 and the training manipulation to rule out the regression-to-the-mean account (pp. 8, 11) |
| Subjects | Cornell undergraduates: 65 (humor), 45 (logic), 84 (grammar; 36 returned for phase 2), 140 (Wason logic, trained vs filler) |
| Metrics | Percentile self-estimates; absolute item-count estimates; item-by-item self-grading (metacognitive skill); grading five peers' tests |
| Evidence | Quartile miscalibration tables/figures; mediation via Baron-Kenny with performance held constant (p. 10) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Bottom quartile, humor | At the 12th percentile, estimated ability at the 58th (p. 3); an overestimate of 46 percentile points (p. 4) |
| Bottom quartile, logic | Estimated 14.2 items right of 20 vs 9.6 actual — "overestimated ... by nearly 50%" (p. 5) |
| Bottom quartile, grammar | At the 10th percentile, estimated ability 67th and score 61st (p. 6) |
| Bottom quartile, Wason | Believed themselves average while scoring near zero: "they thought they had answered 5.5 problems correctly. In fact, they had answered an average of 0.3 problems correctly" (p. 8) |
| Metacognitive deficit | Spotting peers' competence: mean r = .37 (bottom) vs .66 (top), p < .05; absolute grading error 17.4 vs 9.2 (p. 7) |
| Social comparison fails | After seeing peers' superior work, bottom quartile did not revise down (ns); top quartile revised up (p. 7) |
| Training restores calibration | Trained bottom-quartile self-grading 9.3 vs 3.5 untrained; their self-estimates fell toward truth while untrained percentile estimates did not move — though untrained raw-score estimates moved the wrong way, 5.8→6.3, p < .02 (pp. 8-10) |
| Mediation | Performance predicts metacognitive skill (β = .75); skill predicts inflated self-assessment with performance held constant (p. 10) |
| Competent underestimation | Top quartile underestimated comparative standing via false consensus — an error about others, not self (pp. 7, 11) |

## Quotes

- "Not only do these people reach erroneous conclusions and make unfortunate choices, but their incompetence robs them of the metacognitive ability to realize it." (p. 1)
- "The miscalibration of the incompetent stems from an error about the self, whereas the miscalibration of the highly competent stems from an error about others." (p. 7)
- "Whether the task is difficult because of the nature of the task or because the person is unskilled, the end result is a large degree of overconfidence." (p. 12)

## Limitations and threats

- Authors' own: an "exploration", not a complete account — other quartiles' smaller above-average bias is unexplained by the metacognitive story; the effect needs domains where knowledge approximately equals competence plus a minimal-knowledge threshold (p. 12); people clearly perceive incompetence in some domains (their own examples) (p. 12).
- Not admitted: the entire corpus relies on splitting scores into quartiles of a noisy test — a regression-to-the-mean/measurement-error critique of these exact contrasts exists in the later literature (not cited here); percentiles are relative, matching only the comparative treatment of confidence; humor-as-ability is weakly construct-valid. This is the opening: the thesis does not need KD's comparative frame — it needs their *stratified* claim (low competence, high confidence co-occur), which survives measurement critiques because the thesis observes outcomes (test passes) independently of the student's belief.

## Takeaway

The chapter cites Kruger and Dunning for one load-bearing claim and one design consequence: beginner programmers' per-item confidence is a biased signal, biased most exactly on the weakest items — so a confidence gate that merely asked students to feel less sure would fail; the gate must trigger *execution-based evidence* (which exists for free in programming but costs effort to collect), converting available feedback into used feedback.

## Snowball

- Backward: Lichtenstein & Fischhoff (1977) calibration-by-difficulty; Ross, Greene & House (1977) false consensus; Dunning, Meyerowitz & Holzberg (1989); Vallone, Griffin, Lin & Ross (1990); Wason (1966).
- Forward: large critical/reanalysis literature plus thousands of citations — to run through OpenAlex citing list filtered for metacognition-in-CS-education work.
