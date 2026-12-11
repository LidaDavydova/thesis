# PoursabziSangdeh2021 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/PoursabziSangdeh2021.md` (67-pp arXiv v5 layout: body pp. 1-26, refs from p. 27, appendices after). p. 9 is a pdftotext-patched page (Fig. 2 captions only) — no facts quoted from it.

## Frame

- p.1 — Title "Manipulating and Measuring Model Interpretability"; Microsoft Research; CHI '21; arXiv 1802.07810v5. Thesis: interpretability is a latent human property; must define by behavior, "testing over intuition".
- p.3 — Interpretability = manipulable factors (features, transparency, UI) × measurable outcomes: (1) simulate model predictions, (2) follow predictions when beneficial, (3) detect and correct model mistakes. N=3,800 across four pre-registered experiments (abstract; digits obfuscated in converted text).
- pp.3-4 — Domain: NYC apartment prices (StreetEasy, Upper West Side), 8 features; two linear models (2-feature vs 8-feature) CONSTRAINED to identical predictions on shown apartments (r² 82%); ONLY presentation varies. "Broken leg problem": participants always see all 8 features, can outgrow the 2-feature model.
- p.10 — Design 2×2: clear (visible coefficients) vs black-box × 2 vs 8 features; + no-model baseline; MTurk psiTurk; Ex1 N = 1,250 (flat $2.50), training 10 apartments with feedback, test 12 (10 typical + 2 unusual last, model overprices them).
- p.11 — Confidence elicited in Ex1/Ex2: 5-point scales on (a) simulation guess, (b) model's prediction, (c) own prediction. Models explain 82% of variance; predictions rounded to nearest $100,000.

## Experiment 1 results (pp.12-16)

- p.12 — H1 SIMULATION: clear-2 dramatically better at simulating model (biggest pairwise simulation gap $129k, p.24).
- p.13 — H2 DEVIATION: NO significant difference in following the model between conditions — clear-2 not followed more than bb-8.
- p.13 — H3 apartment 11 (mildly unusual): no condition differences (one-way ANOVA n.s.).
- p.14 — apartment 12 (very unusual: 1 bed 3 bath 726 sqft): clear-model participants followed the overpriced prediction MORE closely than black-box participants — i.e., clear models HURT error detection (main effect of transparency significant; also Ex2 replication significant).
- p.14 — Post-hoc CONFIDENCE: clear-2 participants stated MORE confidence in model predictions than bb-8 (+.25 on 5-point scale, significant), yet behavior did not differ. (Ex2 found no confidence difference; effect sizes small — reported on pp.14, 17.)
- p.15 — Model-users beat no-model baseline on TYPICAL apartments (errors higher than model, lower than no-model) but on the ERROR apartment (11) model-users were WORSE than no-model participants; clear model made this worse still. Using the model helped on typical items and hindered on the item where the model was wrong.

## Experiment 2 (pp.16-18): prices scaled to median US (robustness)

- N = 750; H4 simulation replicates; H5 deviation null replicates (reported null); H6 confirmed pre-registered direction: clear models less able to detect/correct the sizable mistake, more for more-unusual apartment 12 (significant).
- p.17 — Post-hoc: prediction errors small practical differences (~3% of price max pairwise).

## Experiment 3 (pp.18-20): weight of advice + human expert

- N = 1,000; new measure weight of advice = (final − initial)/(model − initial); initial predictions for all 12 apartments collected BEFORE model shown (to avoid internalization contamination — pilot showed clear-2 leaked into initial predictions).
- p.20 — Replicates: no difference in following clear-2 vs bb-8; participants followed a "Human Expert" label no more closely than black-box models (contrast Logg et al.: experience with the advisor during the task washes out source effect).
- p.20 — Detection difference NOT found in Ex3 — motivated Ex4.

## Experiment 4 (pp.20-24): information overload vs anchoring account

- N = 800; 2×2: clear vs black-box × outlier-focus message vs none; no simulation step (anchoring removed); two synthetic overpriced apartments (726 sqft 1-bed-3-bath and 350 sqft).
- p.23 — H11: outlier-focus message significantly increased correction of model mistakes (both apartments).
- p.23 — H12: without message, clear < black-box correction replicates (significant).
- pp.23-24 — H13: WITH message, clear and black-box equally able to detect — overload account supported: detail visible with clear models overwhelms noticing unusual feature values.
- p.24 — Post-hoc Ex1: clear-8 condition had highest prediction errors of all conditions.

## Discussion (pp.25-26)

- Recommendations: alert when data point may be an outlier (auxiliary model); ask people for their own predictions BEFORE showing the model's prediction (encourages inspecting the data point; cites Kim et al. 2017); hide model internals by default, reveal on request.
- "testing, not intuition, should be used to assess whether these goals have been met."
- p.24-25 — Limitations (authors): laypeople only; linear regression only; one domain; equal-prediction constraint may not hold where deep models win; broken-leg confound; anchoring on simulations in Ex1-2.

## For this thesis

- Strongest evidence in the corpus that UNDERSTANDING/DETAIL ≠ better oversight: more interpretable presentation made error detection WORSE (overload), Ex1/Ex2/Ex4.
- Stated confidence in model predictions diverged from following behavior (Ex1 post-hoc) → caution for treating self-report confidence as reliance; supports measuring behavior (examination rate) not just confidence (RQ2/RQ3 design).
- Help/harm asymmetry: model use helps on typical items, harms on the item where model errs → verification is exactly a per-item allocation problem; converges with MooreHealy/KD hard-item asymmetry.
- "Ask people first" recommendation = the alone-first/AoR protocol; same anchoring caveat we inherit from Schemmer2023Appropriate: initial predictions anchor final answers — cite for our trial-order design justification.
- "Hide internals until requested" ≈ availability gating of support — a direct precedent for gating evidence availability rather than forcing it.
- NOT about: code, LLMs, education, adaptive policies, verification TIME.
- Method gold standard: 4 pre-registered high-powered experiments — usable to argue what good evidence looks like in this literature (and that chapter-2's explanation-scepticism rests on such designs).
