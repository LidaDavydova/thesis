# Bucinca2021 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Bucinca2021.md` (21 pp ACM layout; body pp. 1-18, refs pp. 18-21). ACM italics obfuscate many F/p statistics — statistics cited in words except clean marginal means.

## Paper

- Buçinca/Malaya/Gajos. "To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making." PACMHCI 5(CSCW1) Article 188, April 2021, 21 pp. arXiv 2102.09692. DOI 10.1145/3449287. Citations: see summary header.
- p.1 — Abstract: N=199; three cognitive forcing interventions vs two simple XAI approaches vs no-AI baseline; cognitive forcing significantly reduced overreliance vs simple XAI; trade-off: designs reducing overreliance most got least favorable subjective ratings; NFC (Need for Cognition) audit — interventions benefited high-NFC participants more on average.
- pp.1-2 — Human+AI teams usually inferior to AI alone [2,7,9,26,30,41,59]; explanations did not fix overreliance [2,7,30,40,67]; dual-process lens: System 1 heuristics, System 2 costly; XAI design assumes analytic engagement that rarely happens.
- p.4 — Definitions: educational strategies (metacognitive debiasing for *future* decisions) vs cognitive forcing functions — "interventions which take place at the decision-making time and encourage the decision-maker to engage analytically with the decision at hand" (quote p. 4); clinical CFFs more effective than education [42,55].
- p.5 — Three CFF prototypes from clinical practice → HCI: decide-before-seeing-AI (counters anchoring [26]); slowing down presentation [50]; on-demand advice (avoids reactance to unsolicited advice [21]); preference-performance tension evidence [18,29].
- p.5 — H1a CFF improve performance on incorrect-AI items vs SXAI; H1b overall teams; H2 negative correlation acceptability vs performance on wrong-AI items.

## Design

- p.6 — Task: nutrition for laypeople — replace highest-carb ingredient with low-carb flavor-similar one, two menu choices ~10 items each; images of meals.
- p.7 — Six conditions: no-AI; *explanation* (recognized ingredients + top-4 substitutions with carb-reduction and flavor-similarity feature bars); *uncertainty* (adds "The AI is X % confident in its suggestion" only when AI uncertain); CFF *on-demand* (suggestion hidden behind "See AI's suggestion" button); CFF *update* (decide without AI first, then see suggestion+explanation, may update); CFF *wait* (30 s "AI is processing the image" delay before suggestion).
- pp.7-8 — Simulated AI: 75% accuracy on carb-source recognition, lookup tables not a trained model (controlled error type/prevalence); flavor similarity from FlavorDB 936 ingredients, harmonic mean ranking; feature explanations comparable to SHAP.
- p.8 — Procedure: MTurk; 26 questions in 2 blocks of 13; each participant in 2 conditions (1/block); practice question per block discarded; 6 wrong-prediction questions (3 per block), positions fixed, order randomized; subjective questionnaire per block; 4-item NFC subset (highest loadings from [11]) after first block, median split.
- p.8 — Participants: 260 recruited, US adults; mean 15 min; $2.5 (≈$10/h) + $3 batch bonus; 49 excluded (>55% off-menu ingredient choices AND 0 accuracy), 12 exploratory-only; 199 retained; p.9 demographics (191): Mage 37.09, SD 10.74, 65.44% male, 85.86% college-educated.
- pp.9-10 — Measures: overall performance, carb-source detection, carb reduction, flavor similarity; OVERRELIANCE = agreement with incorrect AI; human error = different-from-AI incorrect on wrong-AI items; subjective: preference, trust, mental demand, system complexity (5-point items); mixed-effects models, condition fixed, participant random; Holm-Bonferroni; marginal means; Cohen's d with random effects [64].

## Results

- p.10 — All AI conditions beat no-AI overall (any measure); no SXAI-vs-CFF difference on overall metrics (H1b NOT supported). On wrong-AI items CFF improved all four objective metrics significantly more than SXAI (H1a supported); but no-AI still better than both AI categories on wrong-AI items.
- p.11 — Decision distribution on wrong-AI items (overall): CFF correct .27 vs SXAI .08 (significant); overreliance SXAI .30 vs CFF .26 (n.s.); human error no difference. Carb-source detection: CFF overrelied .27 vs SXAI .49 (significant), correct .27 vs ... — distributions χ² significant; no within-category differences.
- p.12 — Subjective: preference higher with AI than no-AI; no-AI most mentally demanding; SXAI least complex; trust SXAI > CFF n.s. Correlations (Fig. 2 pp. 13): trust & preference NEGATIVELY correlated with performance on wrong-prediction items; mental demand positively correlated with carb detection on wrong items. Fig. 3 (p.14): trust positively correlated with overreliance on carb-source detection (r=.14, p=.04 correct-... wrong-predictions line), n.s. for overall decision.
- p.14 — NFC split: high NFC overall M .44 vs low NFC .23 (F, p≪.0001, text); disaggregated (Tables 4-5 pp. 14-15): CFF significantly improved high-NFC overall and carb performance on wrong-AI items (overreliance reduction significant for high NFC only); low NFC: carb detection improved, overall performance not; overreliance changes n.s. for low NFC.
- p.16 — Subjective by NFC: high NFC trusted and preferred CFF significantly less than SXAI and found them more complex; low NFC no subjective differences → cognitive forcing risks intervention-generated inequality: benefit concentrates in the already-advantaged high-NFC group.
- p.16 — Discussion: even with CFF teams remained below AI-alone (75%); overreliance reduced but not eliminated ("the cognitive forcing functions reduced, but not yet eliminated, overreliance on the AI" quote p. 16).
- p.17 — Proxy-task caveat: proxy tasks are strong cognitive forcing → proxy-based XAI evaluations likely overestimate human performance [Buçinca2020 proxy paper ref 7]; tailoring suggestion quote p. 17: "stricter interventions might benefit more and still be accepted by people with lower intrinsic cognitive motivation".
- p.17 — Limitation: single non-critical lay task; generalization untested; experts also heuristic [4,6,17,42].

## For this thesis

- Buçinca = the cognitive-forcing citation for the static arm's intervention class: same-family interventions (forcing deliberation at decision time) cut overreliance but never reach AI-alone performance and are disliked — mirrors and grounds the thesis's static-vs-adaptive contrast; the *on-demand* condition is the direct ancestor of verification *availability* gating.
- Trade-off quote (p.3) "people over-relied less on the AI when exposed to the conditions that they found more difficult, preferred less, and trusted less" → the thesis's efficiency argument: acceptance is not the success criterion; accuracy/effort is.
- NFC moderation: effort-inducing interventions unequally effective by cognitive motivation — parallels the thesis's initial-confidence strata (who benefits from forcing?) and the IGI audit template (disaggregate trial results by stratum).
- The unclosed gap (their own conclusion): forcing reduces but never eliminates overreliance, and never makes teams beat AI-alone → the thesis's escalation idea: not more deliberation pressure, but independent evidence (execution) delivered conditionally.
- Not for: code, LLMs, education field, verification TIME measurement (they measured no time), confidence elicitation.

## Evidence-format findings (2026-12-11) — verification-evidence design for benchmark `select_impl`

- Where friction belongs: if the goal is more engagement, put it in a REQUIRED ACTION, not in
  harder-to-read evidence — the acceptability trade-off quote (p. 3) shows effectiveness
  rising with difficulty users disliked. Relevant if the benchmark tasks turn out too easy:
  add a forcing step (predict the failing candidate before opening the evidence), not an
  opaque evidence format.
- CF3 never eliminated overreliance (p. 3), so forcing alone is not the answer either; it is
  the fallback lever, ranked below instance difficulty and non-decisiveness.
