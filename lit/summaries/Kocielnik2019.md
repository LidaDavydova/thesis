# Kocielnik2019 — Will You Accept an Imperfect AI? Exploring Designs for Adjusting End-user Expectations of AI Systems

| Field | Value |
|-------|-------|
| Key | `Kocielnik2019` |
| Authors | Krzysztof Z. Kocielnik, Saleema Amershi, Paul Bennett (Microsoft Research) |
| Venue | CHI 2019, DOI 10.1145/3290605.3300641 |
| Rank | A*/Q1 flagship HCI conference (core ranking, not re-checked) |
| Citations | 482 (OpenAlex, 2026-12-12) |
| Section | The interventions section, cognitive forcing and expectation-setting subsection (the expectation-setting side of the title) |
| Tier | 2 — key sections |

## Contribution

Honest, algorithm-agnostic techniques that set end-user expectations of an imperfect AI before first use — an accuracy indicator, an example-based explanation, and a performance-control slider — shown to recalibrate expectations and preserve acceptance when experience disconfirms them, without touching objective task performance (pp. 1-3, 8-11).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 3 | Expectation–experience confirmation drives acceptance of imperfect AI — the attitudinal half of reliance; no reliance behaviour measured (pp. 2-3) |
| Verification-as-cost | 2 | Error-recovery-cost asymmetry argument for tuning system errors; 15-second interventions as cheap design moves (p. 11) |
| Code/LLM context | 0 | 2019 email-classification assistant, pre-LLM (pp. 4-5) |
| Experimental method | 4 | Two controlled studies (N = 150 and 400) with fixed AI behaviour scripts and explicitly stated hypotheses H1.1-H3.1 (no pre-registration); mixed-cell exclusions cap at 4 (pp. 7-10) |
| Education relevance | 0 | None |

**9/20 — MEDIUM.** The load-bearing citation for the expectation-setting slot of the interventions section and a warrant for two thesis design choices: objective accuracy (not acceptance) as the primary outcome — expectation interventions move attitudes while performance stays unchanged (p. 11); and asymmetric escalation thresholds — error types differ by recovery cost (p. 11). Serves the escalation-rule rationale of RQ1/RQ2 indirectly.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Two between-subject controlled studies on a scripted AI assistant; expectations → acceptance chain (pp. 4-9) |
| Validation | AI behaviour fixed by scripts at 50% accuracy; FP/FN balance the only manipulation between High-Precision and High-Recall versions; pre-exposure balance checks in Study 2 (p. 5, p. 10) |
| Subjects | Internal crowdworkers US: 116 retained of 150 (Study 1), 325 retained of 400 (Study 2), attention/performance exclusions (pp. 7-9) |
| Metrics | Expected-accuracy and understanding/control scales; 5-item acceptance scale (α = .81); satisfaction; objective task accuracy and completion time (pp. 5-11) |
| Evidence | Independent t-tests; exclusion rates 23%/19% reported (pp. 8-10) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Each technique moves its target expectation | Indicator lowers expected accuracy; explanation raises understanding; slider raises control — all significant (p. 8) |
| Error-type tuning backfires on acceptance | Same 50% accuracy, but the false-negative-heavy High-Precision version is perceived as far less accurate and less accepted than the High-Recall version (pp. 9-10) |
| Interventions help only the disappointing system | Acceptance effects concentrated on the High-Precision version; no gain where experience already met expectations (p. 10) |
| Attitudes move, performance does not | Objective task accuracy and time unchanged with interventions — expectations are an attitude channel (p. 11) |
| Recovery cost explains the asymmetry | False positives are cheap to dismiss, false negatives force manual work; optimal error balance follows recovery costs (p. 11) |
| Cheap by construction | Users spent seconds on the interventions versus minutes on task — framing has negligible time overhead (p. 11) |

## Quotes

- "focus on High Precision rather than High Recall of a system performing at the same level of accuracy can lead to much lower perceptions of accuracy and decreased acceptance." (p. 12)
- "the optimal balance of precision and recall is likely in part a function of the cost of recovery from each of these error types" (p. 11)

## Limitations and threats

Authors' own (p. 11): mixed-technique cells dropped for pre-existing imbalance, so combination effects unknown; casual passive-assistive system — conclusions explicitly not carried to high-criticality domains where consequence severity dominates.

Not admitted by the authors: expectations were set once before a single short session, so no account of whether recalibrated expectations survive repeated use or feedback — the thesis's repeated-trials setting is exactly where expectation effects would have to prove durability; and acceptance was measured for a system the participant never depended on for anything, so acceptance-change magnitudes should not be read as stakes-bearing trust change. This is the opening: the thesis treats expectations/acceptance as secondary, and gates on behaviorally consequential confidence with independent evidence instead.

## Takeaway

Expectation-setting is a real but shallow lever: it recalibrates what users believe about AI accuracy and keeps them satisfied when reality disappoints, without changing how well they perform. For the thesis this justifies ranking accuracy and verification effort above attitudes, supplies the error-cost-asymmetry logic behind escalation thresholds, and supplies the honest-indicator idea as a static-arm ingredient.

## Snowball

- Backward (verify before citing): Lohaus & Hullman expectation-experience work; Zhang et al. on expectations of ML; Expectation Confirmation Model literature (Bhattacherjee).
- Forward: OpenAlex citing list not yet run.
