# Bucinca2021 — To Trust or to Think? Cognitive Forcing Functions Can Reduce Overreliance on AI

| Field | Value |
|-------|-------|
| Key | `Bucinca2021` |
| Authors | Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos (Harvard; Lodz University of Technology) |
| Venue | PACMHCI 5(CSCW1) Article 188, April 2021, DOI 10.1145/3449287, arXiv 2102.09692 |
| Rank | Q1 CSCW-family journal (SCI-Indexed per venue page) |
| Citations | 2441 (OpenAlex, 2026-12-12) |
| Section | The interventions section, cognitive forcing and expectation setting subsection in particular |
| Tier | 1 — read in full |

## Contribution

Names and operationalizes the intervention class this thesis reacts to: cognitive forcing functions — decision-time interventions that force analytic engagement — beat standard explanations at cutting overreliance on an erring AI, at a measurable cost in preference, trust and perceived difficulty; a Need-for-Cognition audit shows the benefit is unevenly distributed across users (pp. 1, 14-17).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 4 | Overreliance on wrong AI advice is the thesis's negative outcome; trust/preference trade-off central; but no confidence elicitation or calibration measurement (pp. 9-10) |
| Verification-as-cost | 4 | The whole design is effort-as-intervention (decide first, wait, on-demand) with explicit difficulty/complexity costs measured; on-demand is the availability-gating ancestor (pp. 5, 7) |
| Code/LLM context | 0 | Nutrition domain, simulated lookup-table AI, no LLM (pp. 6-8) |
| Experimental method | 4 | N=199 mixed design, controlled error prevalence, mixed-effects models, preregistration absent but hypothesis-driven; simulated AI caps at 4 (pp. 7-10) |
| Education relevance | 1 | Cites education's active-learning results as analogy only (p. 5) |

**13/20 — HIGH.** The static arm of the thesis experiment stands in this paper's intervention family: the founding citation for forcing-deliberation designs, their quantified limits (never beats AI-alone; disliked) and their uneven effects across users — exactly the three reasons the thesis escalates to independent evidence instead of deliberation pressure. Serves the design rationale for RQ1/RQ2 and the stratification logic of RQ3.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Mixed design, 6 conditions (no-AI, explanation, uncertainty, on-demand, update, wait), lay nutrition task, simulated AI with controlled accuracy (pp. 6-8) |
| Validation | Lookup-table AI at fixed accuracy with controlled wrong-prediction prevalence; 6 wrong-AI items per participant; attention exclusions for participants repeatedly selecting an invalid replacement ingredient (p. 9) |
| Subjects | MTurk adults US; 199 retained of 260 (p. 9); Mage 37.09 SD 10.74, ~15 min paid task (p. 8) |
| Metrics | Overreliance = agreement with wrong AI; correct/reliance distributions; 5-point preference/trust/demand/complexity scales; NFC median split; mixed-effects, Holm-Bonferroni (pp. 9-10) |
| Evidence | Category-level tests SXAI vs CFF with human-error control; correlation battery for H2 (pp. 10-14) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Cognitive forcing beats explanations on wrong-AI items | Carb-source detection correct .27 vs .08 (F = 24.11, p < .0001); overall correct .09 vs .03; H1a supported (p. 11) |
| But overreliance falls only modestly | .26 vs .30 n.s. overall; detection overreliance .48 vs .64 significant (F = 9.24, p = .003) (p. 11) |
| Teams never beat the AI | Even forced engagement stayed below AI-alone accuracy; forcing "reduced, but not yet eliminated" overreliance (pp. 1, 16) |
| Forcing is disliked where it works | Most effective conditions least preferred, least trusted, most demanding — H2 confirmed; trust correlated with more overreliance on detection (pp. 3, 12-14) |
| Benefit concentrated in high-NFC users | CFF significantly improved high-NFC participants; low-NFC overall performance unchanged, though their carb-source detection did improve significantly (p. 15); high-NFC disliked forcing most — inequality risk (pp. 14-17) |
| Explanations alone do nothing for reliance | SXAI conditions left overreliance high and produced positive trust-overreliance coupling (pp. 11-14) |

## Quotes

- "people over-relied less on the AI when exposed to the conditions that they found more difficult, preferred less, and trusted less" (p. 3)
- "the cognitive forcing functions reduced, but not yet eliminated, overreliance on the AI" (p. 16)
- "stricter interventions might benefit more and still be accepted by people with lower intrinsic cognitive motivation" (p. 17)

## Limitations and threats

Authors' own (pp. 16-17): single non-critical lay task; experts also rely on heuristics but were not studied; proxy tasks are themselves strong cognitive forcing, so proxy-based evaluations overestimate real performance [their 2020 study]; NFC split via a 4-item subset; simulated AI rather than a real model.

Not admitted by the authors: no verification channel exists in their world — every condition manipulates the *timing of advice*, never the *availability of independent evidence*, so their ceiling ("never beats AI-alone") is a property of advice-only designs, not a proof that engagement is futile; and the acceptability measures are per-block snapshots, so they cannot separate initial friction from learned preference — the distinction a repeated-trials design like the thesis can make. This is the opening: where deliberation pressure saturates, the thesis changes the information environment instead (execution evidence on demand), and measures effort, not just accuracy.

## Takeaway

Buçinca gives the thesis three load-bearing facts: forcing deliberation reduces overreliance more than explanations do (static-arm rationale), it never closes the gap to machine-alone accuracy and it is disliked precisely where it works (why a better allocation, not more pressure, is needed), and its benefits skew by user disposition (why the thesis reports by confidence stratum). The on-demand condition is the closest ancestor of the thesis's verification-availability gate.

## Snowball

- Backward (verify before citing): Arkes/Fayos/Joyner decide-first anchoring [26]; Soll slowing-down [50]; Bhatia/alter on-demand reactance [21]; Rozier/Linder clinical CFF [42,55]; Deslauriers active-learning education results [18]; Buçinca et al. 2020 proxy-tasks paper [7].
- Forward: OpenAlex citing list not yet run (candidate: Cognitive Forcing for Better Decision-Making partial-information study in `readings.md` Tier 1, DOI 10.1145/3710946).
