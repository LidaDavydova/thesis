# Kocielnik2019 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Kocielnik2019.md` (14 pp; body pp. 1-12, refs pp. 13-14). Statistics render cleanly in this conversion (no italics garble observed), but still cite conservatively.

## Paper

- Kocielnik/Amershi/Bennett. "Will You Accept an Imperfect AI? Exploring Designs for Adjusting End-user Expectations of AI Systems." CHI 2019, DOI 10.1145/3290605.3300641. 482 citations (OpenAlex 2026-12-12).
- p.1 — Abstract: expectation-setting BEFORE first use of an imperfect AI; same-50%-accuracy system tuned to avoid FP vs FN is perceived and accepted very differently; three expectation-adjustment techniques significantly increase acceptance.
- pp.1-2 — Contributions: (1) three techniques — Accuracy Indicator (states accuracy), Example-based Explanation (understanding), Performance Control (adjust threshold); (2) they preserve satisfaction/acceptance of imperfect AI; (3) High-Precision tuning (avoid FP) → LOWER perceived accuracy and acceptance than High-Recall at identical overall accuracy — error-recovery cost drives it.
- pp.2-3 — Frame: Expectation Confirmation Model — satisfaction = experience minus expectation; expectations formed via external information / reasoning-understanding / first-hand experience → one technique per mechanism; prior manipulation studies used deception/framing, theirs is honest and algorithm-agnostic.
- pp.3-4 — H2.1 indicator lowers expectation gap; H2.2 explanation raises understanding; H2.3 control raises feeling of control; H3.1 intervention raises acceptance vs none; H1.1 (practitioner belief) predicted High Precision better — tested and rejected.

## System

- pp.4-5 — Scheduling Assistant mimicking MS Outlook web inbox; AI detects meeting requests in email text, highlights them; Enron-corpus 28 emails, two-coder agreement; classifier trained on 85 labeled emails (93.83% on training set), then FIXED behavior scripts.
- p.5 — Pretest on internal crowdwork: nominal expected accuracy 75% (SD 10%) → system set to 50% to sit below expectations; High Recall: 8 FP + 2 FN, precision 38.5%, recall 71.4%; High Precision: 2 FP + 8 FN, precision 71.4%, recall 38.5%; both 50% accuracy (p. 5).
- pp.5-7 — Designs: Accuracy Indicator = gauge + number + text; Example-based Explanation = 4 graded example sentences with system decision + verbal confidence, implicitly shows mistakes; Control Slider = threshold adjust FP/FN balance with visual dot examples; simplicity + viz-and-text combined; slider anchored "Fewer detections—some requests might be missed" vs "More detections—more non-requests might be suggested".

## Study 1 — impact on expectations

- p.7 — N=150 (25/condition, 6 conditions incomplete factorial — slider never alone), internal crowdwork US, mean 5:21 min, $1.35; procedure: intro → 4-email demo → initial expectations → one condition → attention check → post measures.
- p.8 — 34 (23%) attention-check exclusions, 116 retained. H2.1 supported: Indicator lowers expected accuracy M 6.77 vs 7.92 on 11-point % scale (p < .01), closer to true 50%. H2.2 supported: Explanation raises understanding M 5.90 vs 5.44 (p < .05). H2.3 supported: Slider raises control M 5.62 vs 4.67 (p < .001); 87% moved slider; Indicator slightly LOWERS control (p = .048).

## Study 2 — task-based evaluation

- p.9 — N=400 (25/cell, 16 conditions = 8 × {HR, HP}), task = handle 20 emails with the fixed-behavior assistant; mean 10:35 min, $2.45; 75 (19%) exclusions → 325; acceptance = mean of 5 TAM-derived items (Cronbach α 0.81).
- pp.9-10 — H1.1 REJECTED, direction reversed: High Recall → higher perceived accuracy M 7.09 vs High Precision M 5.75 (p < .001; ≈13 percentage points apart, true accuracy 50% for both) (p. 9), and higher acceptance M 5.65 vs 5.12 (p < .001) (p. 10); pre-exposure balance verified.
- p.10 — H3.1 PARTIALLY supported: techniques raise acceptance only for the disappointing HP version: post-use acceptance Pure-techniques M 5.23 vs Baseline M 4.56 (p < .05); HR version no effect (p = .16, delta p = .90); satisfaction HP M 4.43 vs 3.86 (p = .05); mixed-technique cells excluded for pre-imbalance.
- p.11 — OBJECTIVE performance unchanged: task accuracy Baseline M 0.91 vs techniques M 0.88, completion time 5.38 vs 4.85 min — n.s.: expectation interventions move attitudes, not performance; per-technique: only Slider (p < .05) and Indicator (p < .1) improved acceptance change in HP.
- p.11 — Cost of intervention: users spent 15.45 seconds (SD 34.3) looking at interventions vs 5.54 minutes (SD 6.4) on task — significant acceptance effects at trivial time cost.
- pp.11-12 — Discussion: techniques work only where expectations were disconfirmed (HP), not where experience met expectations (HR); FP cheap to recover (ignore highlight — perceptual load), FN expensive (manual work) → "the optimal balance of precision and recall is likely in part a function of the cost of recovery from each of these error types" (p. 11); generalizes to passive assistive systems where the user decides; NOT to high-criticality domains where consequence severity dominates workload.
- p.11 — Limitations: mixed-technique analysis impossible; casual passive-assistive system, not critical support.

## For this thesis

- The section title's "Expectation Setting" citation: what pre-use framing can and cannot do — calibrates expectations and acceptance (subjective) but does NOT change objective performance (p. 11). Thesis uses this to justify why acceptance/instrument-perceptions are secondary outcomes and accuracy/effort are primary.
- Error-recovery-cost asymmetry (FP vs FN) is a direct template for the over-/under-reliance asymmetry: the escalation threshold in the thesis should reflect the asymmetric costs of unnecessary verification (wasted time) vs missed verification (wrong answer accepted) — cite in the escalation-rule rationale.
- Prior-expectation gap (75% expected vs 50% delivered): analog to students over-expecting LLM code correctness; the honest Accuracy Indicator = candidate static-arm ingredient (state observed recommendation accuracy).
- 15-second intervention with measurable effect: efficiency precedent — a cheap gate notification plausibly moves behavior at negligible effort cost, supporting the availability-gate design's low overhead assumption.
- Not for: code, LLM (2019 email ML), confidence elicitation, verification examination behaviour, education.
