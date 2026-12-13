# Vasconcelos2022 — Explanations Can Reduce Overreliance on AI Systems During Decision-Making

| Field | Value |
|-------|-------|
| Key | `Vasconcelos2022` |
| Authors | Vasconcelos, Helena; Jörke, Matthew; Grunde-McLaughlin, Madeleine; Gerstenberg, Tobias; Bernstein, Michael; Krishna, Ranjay (Stanford/UW/Toronto) |
| Venue | IMWUT 7 (CSCW1) Article 129, April 2023, DOI 10.1145/3579605 — note: key says 2022, publication year is 2023; key rename pending Lidia's approval |
| Rank | Q1 (IMWUT/CSCW family) |
| Citations | 835 (OpenAlex, 2026-12-12) |
| Section | The interventions section and the independent-verification section |
| Tier | 1 — read in full |

## Contribution

Five studies (four pre-registered, N ranging 76 to 340 each) establish that explanations reduce overreliance only in the conditions a rational cost-benefit model of cognitive effort predicts — hard tasks, cheap-to-parse explanations, high stakes — and that making the AI's error salient drives overreliance to zero. The paper hands the thesis its theoretical spine: overreliance is a strategic choice, not an immutable cognitive fate (pp. 1-4, 32).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 4 | Overreliance on wrong AI is the thesis's negative outcome, and strategic effort allocation is the thesis's explanatory frame; no confidence measures, so not 5 (pp. 3-4) |
| Verification-as-cost | 5 | The entire framework is cost-benefit accounting for engagement: saliency, parseability and stakes studies are exactly the levers the thesis transplants to code verification (pp. 4, 19-29) |
| Code/LLM context | 0 | Maze-navigation task with a rule-following AI; no code, no LLM (pp. 4-5) |
| Experimental method | 5 | Five studies, four pre-registered, Bayesian LMEMs, saliency-ladder design, behavioral-effort elicitation; small extreme cells are flagged honestly (pp. 5-27) |
| Education relevance | 0 | Not addressed |

**14/20 — HIGH.** The single strongest theoretical warrant in the corpus: if overreliance is a strategic allocation of effort, a gate that makes independent evidence cheap and salient exactly when confidence is low attacks the mechanism, not the symptom. The saliency study's zero-percent floor is the empirical anchor for "people never overrely once they know the AI is wrong" — execution output is the code-domain equivalent of the salient path.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Five studies, 3×2 mixed (S1), between-subject comparisons (S2-S3), blocked-within bonus manipulation (S4), COG-ED effort-discounting elicitation (S5) (pp. 4-26) |
| Validation | Simulated AI with controlled incorrect-prediction rate (accuracy exactly 80%, p. 9) in mazes; pre-registration; Prolific screening (≥50 submissions, ≥95% approval; p. 12); prospect-theoretic ordering rationale for the bonus design (pp. 4-5) |
| Subjects | Prolific adults, N=340 (S1), 340 (S2), 286 (S3), 114 (S4), 76 (S5); flat $4 pay in S1-S3, per-correct-answer bonuses in S4-S5 (pp. 12, 14, 17, 19, 22, 26) |
| Metrics | Overreliance = wrong final answer agreeing with wrong AI; subjective utility = Rmax − R6 from binary search; pairwise contrasts with Bayesian credible intervals (pp. 20-27) |
| Evidence | Bayesian linear mixed models throughout; exploratory S3 contrasts carry intervals but no credibility flags (pp. 6-27) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Overreliance scales with task difficulty | Prediction-only overreliance rises easy→medium→hard, H1a supported (pp. 14-15) |
| Highlight explanations cut overreliance only on hard tasks | Hard Pred−Highlight contrast notable; easy/medium unchanged, H1b/H1c same + H1d yes (pp. 14-15) |
| Cheap-to-parse beats effortful | Written→highlight further reduces overreliance on medium and hard, H2a/H2b supported (pp. 17-18) |
| Saliency has no floor — it reaches zero | Salient condition (AI error made visible) average overreliance 0%, no floor effect; contrasts vs other conditions notable despite tiny cell, huge intervals honestly reported (pp. 19-21) |
| Stakes cut overreliance | High vs low per-answer bonus reduced overreliance, H3a confirmed; explanation effect replicated under both bonuses, H3b confirmed (p. 23) |
| People pay to keep explanations where the model says they help | Subjective utility higher for medium than easy, and for highlight than written, H4a/H5a confirmed via effort-discounting elicitation (p. 27) |
| Prior null results are consistent with the framework | Bansal: task too easy + explanations effortful; Buçinca: CFFs work by raising the cost of following the AI (p. 28) |

## Quotes

- "overreliance is not merely an immutable inevitability of cognition but at least, in part, a strategic choice" (p. 32)
- "we observe that people will not overrely if they know the AI is wrong" (pp. 20-21)
- "simply did not have time to engage with feature-based explanations ... requested evidence that the tool had been clinically validated" (p. 30, summarizing clinicians in prior work)
- "explanations are especially beneficial when tasks are hard" (p. 29)

## Limitations and threats

Authors' own (pp. 29-31): low-stakes toy maze; high-stakes settings untested; generative/open-ended tasks untested; real-world highlight explanations will be incomplete; only perfect explanations were studied; SHAP-style explanations reveal biases, not veracity; crowd workers differ from practitioners; no long-term exposure; NFC moderation mixed; interface micro-details shifted behaviour; trust explicitly out of scope.

Not admitted by the authors: every study gives the participant a decision-relevant oracle inside the interface — the cost-benefit calculus is always between interface elements, so the framework has never been tested when the decisive evidence lives OUTSIDE the system and must be produced by the user (run the tests); and the stakes study manipulated money per answer, not the consequence of a wrong commitment (submitting broken code), which is the thesis's actual benefit asymmetry. This is the opening: the thesis keeps the strategic-choice premise but moves the evidence off-interface — the gate lowers the cost of producing execution evidence exactly when felt confidence is low, converting the saliency result into a mechanism usable for code recommendations.

## Takeaway

Vasconcelos supplies the thesis's load-bearing theory (overreliance = strategic effort allocation, validated across five studies), its strongest single effect (visible error → zero overreliance), a reinterpretation of the corpus's null results (Bansal, Buçinca) that unifies them, and a stakes-manipulation precedent for the trial's incentive design. The gate is best defended in this paper's vocabulary: it does not add information, it re-prices engagement.

## Snowball

- Backward (verify before citing): Bansal et al. 2021 (in bib); Buçinca et al. 2021 (in bib); Arkes/Fayos on decision aids; Tversky-Kahneman effort discounting lineage; Liao et al. clinicians-want-validation study [their ref 37]; COG-ED method paper [their ref 94]; Gonzalez open-domain QA explanations [cited p. 28].
- Forward: OpenAlex citing list not yet run.
