# He2023Knowing — Knowing About Knowing: An Illusion of Human Competence Can Hinder Appropriate Reliance on AI Systems

| Field | Value |
|-------|-------|
| Key | `He2023Knowing` |
| Authors | Gaole He, Lucie Kuiper, Ujwal Gadiraju (TU Delft) |
| Venue | CHI 2023, pp. 1–18, DOI 10.1145/3544548.3581025, arXiv 2301.11333 |
| Rank | CORE A* conference (CHI) |
| Citations | 247 (OpenAlex, 2026-12-23); CrossRef records 110 |
| Section | 2.2 overreliance, 2.5 confidence |
| Tier | 1 — read in full |

## Contribution

First experimental demonstration that metacognitive miscalibration — the Dunning-Kruger Effect, operationalized as overestimated self-assessment — drives *under*-reliance on an AI advisor, and that a tutorial revealing one's own fallibility calibrates self-assessment but repairs reliance asymmetrically: it helps overestimators and significantly *harms* underestimators (pp. 1, 11). Explanations (logic units) do nothing (pp. 10–11). Overestimation is proposed as a measurable indicator of metacognitive bias for personalized interventions (p. 15).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 5 | Self-assessment (a confidence proxy) miscalibration and appropriate reliance are exactly the thesis's confidence→verification construct; the paper itself links DKE to user confidence (p. 2) |
| Verification-as-cost | 2 | No verification channel; effort appears only as time-on-task — low-accuracy participants spent more time (34 vs 30 min, p = 0.018) yet relied worse, a contrast case for RQ2 (p. 13) |
| Code/LLM context | 1 | ReClor logical reasoning with a LogicFormer advisor, no code and no LLM (pp. 5–6) |
| Experimental method | 5 | 2×2 between-subjects RCT, N = 249 after attention exclusions from 314, G*Power-driven sample, nonparametric tests with Bonferroni 0.0125 (pp. 7–8) |
| Education relevance | 3 | Tutorial/calibration intervention design and self-assessment literature (Kruger & Dunning; contrastive feedback), not a coding-education setting (pp. 6, 15) |

**16/20 — HIGH.** This is the foundation for gating verification on confidence: the reason an overconfident beginner accepts a wrong recommendation is measurable before the decision (miscalibration), and the paper's asymmetric warning — the same awareness intervention that helps overestimators damages underestimators — is direct support for allocating *evidence* rather than pushing *awareness*, the thesis's adaptive arm over its static arm.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | 2×2 between-subjects (Tutorial × XAI logic units), ReClor logical reasoning, two-stage decision (initial → AI advice → final), 2 batches of 6 tasks (pp. 5–8) |
| Validation | AI advisor fixed at 66.7% accuracy (4 correct, 2 misleading per batch); 3 attention checks excluded 65 of 314 recruits; tutorial = 4 tasks with contrastive explanations + performance feedback (pp. 6–8) |
| Subjects | Prolific adults, N = 249 retained, Mage 38 SD 12.8, 48.6% female (p. 8) |
| Metrics | Agreement/Switch Fraction, Accuracy-wid, RAIR/RSR (Schaffer taxonomy); self-assessment estimate of 6 correct answers, miscalibration = \|est − actual\|; ATI, TiA trust scales (p. 8) |
| Evidence | Kruskal-Wallis by self-assessment group; Wilcoxon pre/post tutorial; Spearman correlation battery; two-way ANCOVA (pp. 10–13) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Overestimators under-rely and lose | First-batch accuracy 0.72/0.61/0.45 (under/accurate/over), H = 74.06; Accuracy-wid 0.65/0.53/0.28, H = 87.94; RSR 0.67/0.41/0.27, H = 30.23; over-group switches least (0.32) (p. 10) |
| Humans below the AI overall | Human accuracy 56.9% SD 0.16 vs AI 66.7%; agreement 0.665, switch 0.453 (p. 10) |
| Tutorial calibrates self-assessment | Miscalibration 1.67 ± 0.91 → 1.14 ± 1.04, T = 1175.0, p < 0.001 (N = 87 miscalibrated); both groups improve (p. 11) |
| ...but the effect is asymmetric | Underestimators worsen: Accuracy 0.73 → 0.55, RSR 0.72 → 0.30, both p < .001; overestimators improve, n.s. at 0.0125 (Accuracy p = .075) (p. 11) |
| Calibration explains the improvement | Among overestimators Δself-assessment vs ΔAccuracy ρ = −0.770, ρ² = 59.3% (p. 12) |
| Logic-unit explanations do nothing | 57.2% rated them slightly/very slightly helpful; no significant effect on reliance or calibration (pp. 10–11) |
| DKE pattern reproduced | 101/249 overestimated; 73.0% of the low-accuracy quartile vs 11.1% of the high quartile (p. 12) |
| Trust untouched | Tutorial did not change subjective trust (2.996 → 3.016, p = .952); only trait propensity-to-trust shapes trust in AI (p. 13–14) |

## Quotes

- "DKE is closely related to user confidence in decision making, which has been identified as an important user factor" (p. 2)
- "we did not find any significant evidence to support that the logic units-based explanations can amplify the effect of the tutorial intervention in calibrating self-assessment" (p. 14)
- "people more quickly lose confidence in algorithmic than human forecasters after seeing them make the same mistake" (p. 14, quoting Dietvorst et al.)

## Limitations and threats

Authors' own (pp. 15–16): DKE cannot be pre-identified (groups assigned post-hoc by performance); logical-reasoning task, transferability argued by replication across domains; no perceived-understanding data for the explanations; batch-difficulty comparability assumed.

Not admitted by the authors: self-assessment is elicited once per batch ("estimate how many of 6 you got right"), a coarse and single-channel confidence measure — the thesis elicits confidence per trial, which the DKE grouping here cannot do; and the intervention bundles three mechanisms (contrastive explanation, score feedback, AI-fallibility exposure), so the harmful component for underestimators (algorithm aversion after one visible AI mistake, p. 14) cannot be separated from the beneficial one. That indirection is the opening: the thesis never corrects the user's self-view, it offers independent evidence conditionally, so the asymmetry that defeats this paper's tutorial has no channel in the adaptive arm.

## Takeaway

Three load-bearing facts for the thesis: miscalibrated self-assessment (overestimation) is a *measurable*, decision-time predictor of inappropriate reliance (construct for gating on confidence); awareness-style interventions are asymmetric and can harm the group that is already calibrated low (why the thesis escalates to evidence availability, not awareness); and explanations alone do not calibrate anything (echoes Buçinca2021: SXAI conditions left overreliance high). The time-on-task contrast (low performers invest more time, still rely worse, p. 13) feeds RQ2: effort already spent on an answer is not effort spent verifying it.

## Snowball

- Backward (verify before citing): Schaffer et al. 2019 IUI "I Can Do Better than Your AI" [65]; Dietvorst et al. 2015 JEP:General algorithm aversion [12]; Kruger & Dunning 1999 JPSP [43]; Gadiraju DKE crowdwork [29]; Wang & Yin 2021 [79-adjacent explanation comparison]; ReClor dataset / Lai et al. human-AI teamwork [cited p. 5].
- Forward: OpenAlex citing list not yet run (candidates: confidence-adaptive elicitation work in readings.md, e.g. `AsConfidenceAligns`).
