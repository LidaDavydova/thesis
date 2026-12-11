# Schemmer2023Appropriate — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Schemmer2023Appropriate.md` (13 pp; body pp.1-11, refs pp.11-13). IUI '23, DOI 10.1145/3581641.3584066. Corrected Version of Record v1.1 (p.1 footer).

## Framework

- p.1 — Problem: research on appropriate reliance (AR) lacks a common definition and an operational measurement; proposes AoR metric + effect-of-explanations experiment N=200.
- p.1-2 — Why max-reliance is the wrong target, three reasons: imperfect AI increasingly deployed (accepting wrong advice), objective alignment (humans must keep critical questioning), complementary team performance (CTP) potential only via exploiting both sides' strengths.
- p.2 — AR lineage: Lee & See never define AR explicitly (misuse/disuse as examples of inappropriate reliance, quoting [45 p.50]); Wang et al. 2008 define appropriateness by reliance's impact on performance (always rely if AI 99% vs human 50%); Talone 2019: "the pattern of reliance behavior(s) that is most likely to result in the best human-automation team performance" (quoted p.2).
- p.3 — Prior human-AI work measures AR case-by-case (Bussone, Chiang & Yin, Poursabzi-Sangdeh's idea without naming it, appropriate-trust papers); no unified measurement concept [Lai et al. survey].
- p.3 — Reliance is behavior, not attitude: "Reliance itself is defined as a behavior [18, 45]. This means it is neither a feeling nor an attitude but the actual action conducted." (p.3). Trust = Lee&See definition; trust increases reliance but reliance can occur without trust and vice versa; self-confidence also influences reliance [Poursabzi, cited as 59].
- p.3-4 — Error taxonomy: systematic errors (identifiable) vs random errors (not). Only random errors → always follow if AI better on average; systematic errors → case-by-case discrimination; the paper deliberately studies the systematic-error setting.

## AoR metric (their core contribution)

- p.4 — JAS protocol required: initial human decision, then advice, then revised decision; confirmation cases (human == AI) EXCLUDED from reliance measure (otherwise "overlap" inflates apparent appropriateness; ethical distinction between being convinced into error and incapable anyway).
- p.4-5 — Four non-confirmation outcomes: correct AI reliance CAIR (human wrong → follows correct advice); incorrect self-reliance = under-reliance (human wrong, neglects correct advice); correct self-reliance CSR (human right, neglects incorrect advice); incorrect AI reliance = over-reliance (human right, follows incorrect advice).
- p.5 — RAIR = CAIR/CA (follow correct advice | initially wrong); RSR = CSR/IA (hold own | advice wrong). AoR = (RSR, RAIR), both in [0,1]; optimal AoR (1,1) a theoretical goal only — random errors cap it.
- p.5 — AR defined against CTP: AR = 1 iff P(H&AI) > max(P(H), P(AI)) (Eq. 4); appropriateness is objective-oriented, per task.
- p.11 — CTP condition in metric terms: RSR·IA > (1−RAIR)·CA (Eq. 6).

## Hypotheses & model (p.5-7)

- Explanations → RSR (H1a, no direction), → RAIR (H1b), explanations → change in self-confidence (H2), change in confidence → RSR/RAIR (H3a/b), explanations → trust (H4), trust → RSR (H5a −) / RAIR (H5b +).
- p.6 — RAIR mechanism: human initially wrong lacks knowledge; explanation must (a) extend knowledge and (b) allow validating it — child/dog example.

## Experiment

- p.7 — Task: deceptive hotel review classification (Ott et al. 400 deceptive + 400 genuine); SVM advisor, accuracy 86% (down-sampled advice set 50%); explanations = LIME word highlighting, three effect sizes; between-subject: control (AI advice only) vs feature importance.
- p.7 — 16 reviews per participant; stratified sampling 4 per confusion-matrix cell × sentiment; two training rounds with feedback, no feedback during main task; sequential decision with confidence rating (7-pt Likert) before and after advice; reward 5.83 Euro base + 12 Cents per correct.
- p.7-8 — Prolific; 200 recruited, 199 analysed (1 failed manipulation check); age μ=27.5 σ=8.5, 46% male; trust scale 4 items, Cronbach α 0.89.

## Results

- p.8 — Control: RSR 71.87% ±3pp, RAIR 29.59% ±3pp (severe under-reliance); change in confidence 0.19 control vs 0.06 feature (t=−2.33 p=.02) — more confident after AI+explanations.
- p.9 — Explanations: RAIR 29.59% → 38.87% (t=−1.95, p=.05); RSR 71.87% → 69.45% n.s. (t=0.61, p=.54) — explanations reduce under-reliance WITHOUT reducing self-reliance (not blanket more-AI).
- p.8 — Human vs AI-assisted accuracy: significant within-condition difference (feature +2.45pp; control −1.56pp; t=2.29 p=.02) but between-condition accuracy n.s.
- p.9 — CTP NOT reached: team performance not significantly above human alone (AI set at 50%) → AR (their definition) not displayed.
- p.9-10 — SEM (MLR, lavaan, logistic for 0-1 DVs, excellent fit Table 4): H1a no, H1b yes (β 0.08, p<.1), H2 yes (0.13, p<.1), H3a no, H3b yes (0.11, p<.1), H4 no (explanations do NOT move trust), H5a yes trust→RSR β −0.05 p<.01, H5b yes trust→RAIR β 0.06 p<.01. Effect of explanations on RAIR PARTIALLY MEDIATED by change in confidence (p.9).
- p.10 — Discussion: explanations' effect on RAIR confirmed; "the claim that explanations would reduce overreliance [6, 9] does not seem to hold for all kinds of tasks"; "new techniques must be developed to distinguish incorrect AI advice"; no effect of explanations on trust (contrary to prior research).

## Limitations (p.11)

- Deception detection near chance for humans → AR hard to reach; LIME-only generalizability; classification only; sequential setup changes the task (anchoring; alone-first may reduce over-reliance or anchor — possible cause of low RAIR).

## For this thesis

- AoR = the operational metric for "appropriate reliance" the thesis mentions but does not adopt (thesis primary outcomes are accuracy + verification effort; AoR could appear as reliance-secondary framing). The initial-decision requirement matches the thesis trial flow (own answer → recommendation → revised answer): the thesis CAN compute CAIR/CSR-style cells.
- Confidence mediation (H2+H3b): explanations work by raising confidence — caution for the thesis: any support that raises confidence may push RAIR via confidence, not discrimination; RSR unaffected → confidence routes to AI-adoption, not to self-verification. Supports gating on the USER's own confidence measured BEFORE advice.
- p.10 "new techniques must be developed to distinguish incorrect AI advice" — quotable warrant for execution-based verification (the thesis' technique).
- Sequential-protocol anchoring caveat (p.11) — cite when justifying the thesis trial structure.
- Do NOT cite for: code, LLMs, education, verification time.
