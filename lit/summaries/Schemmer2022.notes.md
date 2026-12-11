# Schemmer2022 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Schemmer2022.md` (10 pp AIES'22 layout; body pp. 1-9, refs pp. 9-10). ACM italics obfuscate some statistics (`0*.*53`) — statistics cited in words where uncertain. VENUE NOTE: paper is AIES'22 (Oxford, Aug 2022) per its own header; the queue note calling it IUI 2022 was wrong — check the references.bib booktitle line and fix bib if it disagrees.

## Paper

- Schemmer/Hemmer/Nitsche/Kühl/Vössing (KIT). "A Meta-Analysis of the Utility of Explainable Artificial Intelligence in Human-AI Decision-Making." AIES'22, 10 pp. DOI 10.1145/3514094.3534128, arXiv 2205.05126v2. 176 citations (OpenAlex 2026-12-12).
- p.1 — Abstract + contributions: first statistical meta-analysis of XAI-in-decision-making user studies; XAI-assisted > unassisted performance; NO additional effect of explanations over bare AI predictions; text data > tabular data assistance effect.
- pp.1-2 — Definitions: human performance (no assistance), AI-assisted (prediction only), XAI-assisted (prediction + explanation); final decision legally with the human [5].
- p.2 — Motivating ambiguity cited: feature-based explanations don't help classification [12] vs simulatability usefulness [23]; explanations can convince humans to follow incorrect suggestions [4, 60].

## Method

- pp.2-3 — SCOPUS structured review (vom Brocke methodology) with explicit search string; inclusion: empirical user study + task performance reported for human and AI/XAI on same task; forward+backward snowball; then filtered to classification tasks, accuracy metric, between-subject designs only (within-subject excluded for learning effects).
- pp.3-4 — Effect sizes: between-group SMD, Hedges g correction for n≤20; SDs reconstructed from SE/CIs; shared control groups divided; random-effects model, DerSimonian-Laird τ², Jackson CIs; prediction intervals reported per IntHout [30].
- p.3 — Screening numbers: 393 identified → 33 after eligibility + snowball → 9 articles after metric/design filters (figure p. 3 and text p. 4); sample of 44 studies total (p. 4).
- p.3 Table 1: the 9 studies: Alufaisan (COMPAS/Census/LSAT, anchors), Bansal (book/beer reviews, LIME + expert explanations + confidence + adaptive), Buçinca (fat content images, inductive/deductive), Carton (toxicity text, attention masks), Fügener (ImageNet dogs, certainty), Lai (deception + COMPAS, tutorials), Liu (ICPSR/COMPAS/BIOS, interactive vs static, OOD), van der Waa (diabetes, rules vs examples), Zhang (Census, confidence vs Shapley).
- p.7 — Caveat: authors count confidence displays as "a form of explanation" to keep AI-assisted = predictions only.

## Results

- p.4 — AI vs XAI contrast: 11 studies, 999 observations; pooled SMD 0.07, 95% CI [-0.15, 0.30], not significant; I² = 57.00%; prediction interval [-0.59, 0.74] — future negative effects expected. Best: van der Waa +1.36 example-based (p. 5 table); worst: Alufaisan COMPAS −0.45 (p. 5 tables).
- p.4 — Human vs XAI contrast: 33 studies, 5,083 participants; pooled SMD 0.59, 95% CI [0.39, 0.79], significant; I² = 85.40%; prediction interval −0.54 to 1.71 — "some form of AI advice" effect, NOT an explanations effect (authors' own careful reading on p. 4).
- pp.4-5 — Subgroup by data type (31 studies, 4,702 participants): tabular SMD 0.01 [-0.24, 0.26] not significant (only two articles, 8 studies — authors flag limitation); text SMD 0.72 [0.50, 0.93] significant; subgroup difference significant, Q = 17.81, df = 1, p < .0001 (p. 6); image subgroup too small (2 articles).
- p.6 — Individual-level pattern across studies: humans follow correct AI predictions more often than incorrect ones, and explanations did not change this pattern (phrasing paraphrased from the §4.5 opening sentence spanning columns on p. 6).
- pp.6-8 — Article-level synthesis: Buçinca — example-based explanations best at spotting erroneous AI, rule-based more trusted/preferred; Carton — no effect or negative trend; Lai — XAI-assisted > human but < AI alone even with tutorials; Zhang — confidence displays improve trust calibration but not performance, high human-AI confidence correlation; Fügener — confidence ratings decrease AI adherence; van der Waa + Bansal — explanations increase general probability of accepting AI advice regardless of correctness (contrast p. 8); Alufaisan argues information overload for XAI null effects; Liu — task complexity candidate.
- p.8 — Most individual studies (all but Buçinca) found NO significant XAI-vs-AI difference at study level.

## Discussion/conclusion

- p.9 — Key forward-looking sentence (verbatim): "Therefore, future research should investigate design mechanisms that enable appropriate reliance." Plus: pure acceptance increase is ethically "a form of manipulating people to blindly accept AI advice" (p. 9).
- p.9 — Conclusion: three findings — no significant effect of state-of-the-art explainability techniques on top of AI assistance; positive XAI-vs-human effect; text > tabular effectiveness.
- p.8 — Limitations: online MTurk-only samples; XAI algorithm heterogeneity blocks subgroup-by-algorithm analysis; task design differences; tabular subgroup 2 articles; dispersion metrics extracted from plots by two researchers; NO causal conclusions — synthesis only; AI-assisted contrasts suffer missing dispersion reporting (why only 11 studies).

## For this thesis

- Strongest quantitative backing in the corpus for the explanation-scepticism premise that motivates the confidence gate: across 9 studies' worth of pooled evidence, explanations on top of predictions do not improve decision performance (p. 4), while acceptance of advice rises (p. 8) — exactly the overreliance-by-default the gate must prevent.
- The "explanations did not change error-sensitivity" pattern (p. 6) = meta-level echo of Bansal2021's single-study null: independent studies converge; cite as convergence argument in the interventions section.
- "Design mechanisms that enable appropriate reliance" (p. 9) is a direct, citable research-gap mandate that the thesis answers — a gift sentence for the synthesis section.
- Method template: random-effects meta-analysis with PREDICTION INTERVALS as honest heterogeneity reporting; the thesis can borrow the prediction-interval framing for its own effect estimates (small-n pilot honesty).
- Data-type finding (text ≫ tabular) weakly supports LLM/text-era optimism; code tasks absent — no claim transferable to programming, keep as context only.
- Not for: verification effort/time, confidence gating, education, code, LLMs (sample is pre-LLM classical ML).

## Scoring plan

Construct 4, verification-cost 2, code/LLM 0, method 4, education 0 = MEDIUM 10/20 — quantitative backbone for the explanations subsection; honest ceiling low because no reliance/verification measurement in the pooled outcomes.

## Snowball

- Backward (verify before citing): Alufaisan et al. AAAI 2021 [3]; Carton et al. ICWSM 2020 [12]; Fügener et al. MISQ 2021 [21]; Liu/Lai/Tan PACMHCI 2021 [39]; van der Waa et al. AIJ 2021 [60]; Zhang/Liao/Bellamy FAccT 2020 [67] — candidates for 2.3.1 depth or readings.md Tier 2/3.
- In-bib already: Bansal2021, Bucinca2021, LeeSee2004, Schemmer2023Appropriate.
