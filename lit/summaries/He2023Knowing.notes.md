# He2023Knowing reading notes (2026-12-23, converted/He2023Knowing.md, 18 pp)

- p.1 — CHI '23 paper, He/Kuiper/Gadiraju (TU Delft), DOI 10.1145/3544548.3581025, arXiv 2301.11333. N=249. Question: does the Dunning-Kruger Effect (DKE) hinder appropriate reliance on AI; mitigations: tutorial revealing fallibility + logic-units explanations. Headline findings: participants who OVERestimate performance show UNDER-reliance on AI (hinders team performance); logic-units explanations helped with NOTHING; tutorial highly effective at calibrating self-assessment and improving appropriate reliance among overestimators, but potentially HURT participants with underestimated self-assessment.
- p.2 — RQ1 how DKE shapes reliance; RQ2 how to mitigate. DKE operationalized as overestimated self-assessment (bottom-quartile validation). Two-stage decision making: initial choice, then AI advice, final choice. Under-reliance framing; link to user confidence literature [10,33].
- p.3 — related: XAI benefits limited [3,44]; Wang et al. three desiderata of explanations for appropriate reliance [79].
- p.4 — algorithm aversion (Dietvorst, Denes-Raj) vs appreciation (Logg); Schaffer et al. [65] diner's dilemma: self-proclaimed familiar participants trusted the assistant MORE but relied LESS; explanations sometimes induced automation bias. DKE in HCI: Gadiraju [29] crowdworkers fall prey to DKE.
- p.5 — task: ReClor logical reasoning (multi-choice from context paragraph), high difficulty, used in Lai et al. human-AI team work; two-stage decision making like Green et al. update condition; 3 attention checks; submit disabled 30 s per task page (5 s on attention checks).
- p.6 — explanations: LogiFormer logic units, self-attention matrix, k=5 top units highlighted; per-option. Tutorial: 4 tasks, manually written CONTRASTIVE explanations (why correct answer right AND why user's choice wrong) + performance feedback (actual score).
- p.7 — pilot (Prolific, 10, 30 ReClor questions; 6 passed): two difficulty-matched batches of 6; tutorial batch of 4 (AI correct 2, misleading 2); £7.5/h + £0.05 per correct. Hypotheses H1 less reliance by overestimators; H2 awareness improves self-assessment; H3 awareness -> more appropriate reliance; H4 feedback+explanations facilitate appropriate reliance.
- p.8 — 2x2 between-subjects: Tutorial x XAI. Each 6-task batch: AI correct 4, misleading 2 -> AI accuracy 66.7%. Measures: Agreement Fraction, Switch Fraction, Accuracy-wid; appropriate reliance per Schaffer Table 1 -> RAIR (relative positive AI reliance) and RSR (relative positive self-reliance). Self-assessment: estimate #correct of 6 after AI advice; miscalibration = |est-actual|; self-assessment = est-actual (scale [-6,6]); TiA-Trust (5-pt), ATI (6-pt), TiA-PtT covariates. Power analysis G*Power: f=0.25, alpha 0.0125 (Bonferroni 4 hypotheses), power 0.8 -> N=244; recruited 314 Prolific; excluded 65 for attention checks -> 249 final, Mage 38 SD 12.8, 48.6%F/51.4%M; £2.5 + £0.1 per correct of 16.
- p.9 — procedure figure: pre-task (ATI, TiA-PtT) -> trial 4 cases -> batch1 6 -> post-task (self-assessment, TiA-trust) -> tutorial/trial batch 4 -> batch2 6 -> post-task (self-assessment, trust, explanation helpfulness).

## Results (p.10)
- Conditions balanced 63/62/62/62; mean time 32 min SD 11, no condition difference.
- Covariates: ATI M=3.73 SD 0.99 (6-pt); TiA propensity-to-trust M=2.95 SD 0.60 (5-pt).
- Self-assessment groups per condition: under 15–20, accurate 15–25, over 20–30.
- Overall human accuracy 56.9% SD 0.16 across both batches — below AI accuracy 66.7%; agreement fraction 0.665 SD 0.17; switching fraction 0.453 SD 0.27 → people neither blindly follow nor always reject advice.
- H1 (Table 3, Kruskal-Wallis, first batch): Over estimators are WORSE on everything. Accuracy 0.72±0.16 (Under) / 0.61±0.15 (Acc) / 0.45±0.19 (Over), H=74.06 p<.001; Accuracy-wid 0.65/0.53/0.28 H=87.94; RAIR 0.65/0.58/0.27 H=46.91; RSR 0.67/0.41/0.27 H=30.23; Switch Fraction 0.50/0.53/0.32 H=23.31; Agreement 0.70/0.69/0.59 H=10.87 p=.004. Over-rely LESS (under-reliance) → H1 supported.
- Logic-units XAI: 57.2% rated slightly/very slightly helpful; only 28.3% positive feedback. No significant XAI effect on performance/reliance for any self-assessment group (p.10-11).

## H2, H3, H4 (p.11-12)
- H2 tutorial→calibration (N=87 miscalibrated, Wilcoxon): miscalibration 1.67±0.91 → 1.14±1.04, T=1175.0 p<0.001; under T=229.0 p=0.002; over T=381.5 p=0.012. SUPPORTED. XAI does not amplify calibration.
- H3 tutorial→reliance: OVERALL no significant shift. Split: underestimators get WORSE (Accuracy 0.73→0.55 p<.001; Accuracy-wid 0.68→0.44 p<.001; RAIR 0.68→0.45 p=.006; RSR 0.72→0.30 p<.001). Overestimators improve but NOT sig at 0.0125 (Accuracy 0.46→0.51 p=.075; Accuracy-wid 0.27→0.41 p=.013; RAIR p=.038; RSR p=.020). PARTIAL support, asymmetric: helps overestimators, hurts underestimators.
- Correlations (Table 5): overestimation group, Δself-assess vs Δreliance strongly negative: Accuracy ρ=−0.770 p<.001 (calibration accounts for ρ²=59.3% of improved Accuracy), Accuracy-wid −0.745 (55.5%), RAIR −0.566 (32.0%), RSR −0.359 p=.005 (12.9%). Underestimation: Accuracy −0.512 p=.001 (26.2% of DECREASE), Accuracy-wid −0.385 (14.8%), RAIR −0.293, RSR −0.349.
- H4 two-way ANOVA second batch (Table 7): no Tutorial, XAI or interaction effect sig at 0.0125 (best: Tutorial on RAIR F=4.70 p=.031). NOT supported — author explanation: opposite effects on over/under-estimators cancel out.

## DKE further analysis (p.12-13)
- Quartile split (Kruger&Dunning method): 101/249 overestimated in batch 1. High-accuracy group (63): only 7 (11.1%) overestimators, 35 underestimators; low-accuracy group (63): 46 (73.0%) overestimators. Classic DKE pattern reproduced.
- Table 8 (high vs low accuracy group): Agreement 0.75 vs 0.46 H=54.68; Switch 0.46 vs 0.27; Accuracy-wid 0.74 vs 0.21 H=81.00; RAIR 0.64 vs 0.21; RSR 0.76 vs 0.18 H=46.41, all p<.001. DKE (low-acc) group relies LESS and appropriately LESS.
- Time: high-acc 30 min SD 12 vs low-acc 34 min SD 13 (p=0.018 borderline) — low performers spent MORE time yet relied poorly.

## Trust (p.13-14)
- Tutorial does NOT change subjective trust (2.996→3.016, T=1063.5 p=.952). Intervention calibrated competence perception, not trust in AI.
- ANCOVA (Table 9): only TiA propensity-to-trust shapes TiA-Trust (F=10.21 p=.002, η²=0.040); self-assessment group n.s. (F=1.15 p=.318); ATI n.s. Spearman TiA-PtT↔trust ρ(249)=0.22 p<.001; no correlation PtT↔reliance measures.

## Discussion/limitations (p.14-16)
- Mechanism for under-estimator damage: calibration may flip into over-estimation (illusion of superiority) or algorithm aversion after seeing one AI mistake in the tutorial feedback; quotes Dietvorst et al. [12]: «people more quickly lose confidence in algorithmic than human forecasters after seeing them make the same mistake.»
- Positioning: matches Schaffer et al. 2019 (higher familiarity → less reliance on assistant); contrast Chiang & Yin ML-literacy tutorials (target understanding of AI, reduce OVER-reliance); He et al. target calibration of SELF and reduce UNDER-reliance of overestimators.
- Logic units explanation failure consistent with Wang & Yin 2021 (counterfactuals don't improve calibrated trust where people feel knowledgeable); may add automation bias; users must interpret logic units themselves; authors did not collect perceived-understanding data (admitted limitation).
- Implication for design: overestimation is usable as INDICATOR of metacognitive bias → personalized interventions; tutorials should show strengths AND weaknesses of human and AI.
- Caveats: DKE not pre-identifiable (determined post-hoc by performance); batch difficulty comparability assumed; self-interest/familiarity/availability biases acknowledged (Draws checklist); transferability concern: logical reasoning task only, but DKE replicated across domains [43,65,63,76].
- Conclusion (p.16): DKE → under-reliance → worse performance (RQ1); tutorial mitigates DKE (RQ2) but can mislead underestimators; trust unaffected, trait propensity dominates.
