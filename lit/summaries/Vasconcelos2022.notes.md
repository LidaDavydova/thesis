# Vasconcelos2022 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Vasconcelos2022.md` (38 pp IMWUT layout; body pp. 1-32, refs pp. 32-35+, Bayesian model-spec appendix after; appendix not needed for summary claims). Key `Vasconcelos2022` — actual publication year 2023 (IMWUT 7 CSCW1 Article 129, April 2023); key rename pending Lidia's approval. DOI 10.1145/3579605. Citations in summary header from OpenAlex.

## Paper

- Paper authors per references.bib/CrossRef: Vasconcelos, Helena; Jörke, Matthew; Grunde-McLaughlin, Madeleine; Gerstenberg, Tobias; Bernstein, Michael; Krishna, Ranjay (Stanford / U Washington / U Toronto). The PDF first-page header as converted reads 'Vasconcelos/Jelleyda/Rozier/Humphreys/Miller' — conversion or preprint-header artifact; trust the bib. Published title variant per PDF header: "Explanations Reduce Overreliance on Artificial Intelligence in the Right Conditions: A Cost-Benefit Framework"; bib title (arXiv variant): "Explanations Can Reduce Overreliance on AI Systems During Decision-Making". IMWUT 7(CSCW1) Article 129, April 2023. Funding: Snap Inc. (p. 32).
- p.1 — Abstract: five studies; explanations (highlight, written) reduce overreliance vs prediction-only; when tasks are hard, when explanation is easy to engage with, when benefit of getting it right is higher; cost-benefit framework from behavioral economics validated.
- pp.2-3 — Overreliance defined as following AI when it is wrong (contrast: algorithm aversion avoidance [19]); prior null results: Bansal [4], Buçinca [9] showed explanations don't reduce overreliance; dual-process framing: System 1 low-effort, System 2 analytic; overreliance as "default low-effort strategy".
- p.4 — Cost-benefit framework: engagement with the task (and with explanations) is a strategic allocation of cognitive effort; predictions: harder task alone → more explanation use; easier-to-parse explanation → more use; higher benefit → less overreliance. Maze task chosen for control: AI = algorithm following left-hand wall rule, procedural highlight explanations = visualized steps of the AI's path, written = text summary of the path; difficulty via maze size (easy/medium/hard); left-hand wall guarantees AI errors in specific mazes → controlled wrong predictions.
- pp.5-6 — Study 1 (§5, pre-registered osf.io/a8kqu): 3×2 mixed task difficulty × AI condition; N=350 Prolific total (recruitment detail p.5); base $4/20 min + bonus; exclusion criteria (answered attention items); outcomes: overreliance rate = wrong final answer agreeing with wrong AI; Fig. 2 (p. 6): overreliance increases with difficulty in prediction-only; H1a: overreliance higher medium vs easy, easy vs ... — supported per Table (p. 6-7): difficulty effect confirmed (more overreliance as tasks get harder).
- p.7 — H1b/H1c/H1d: explanation × difficulty — highlight explanation REDUCES overreliance in hard (H1d yes), same easy/medium (H1b, H1c); Table 1 pairwise (means, 95% CI, notable flags): Easy Pred−Highlight ~0 same; Hard Pred−Highlight positive notable (reduction).
- pp.8-10 — Study 2 (§6, pre-registered osf.io/3h8zj): written (LLM-generated — GPT-3 era, template text describing path) vs highlight, medium/hard; N=350 (p. 8); written explanations harder to parse → H2a medium: highlight > written at reducing overreliance (yes), H2b hard: yes; Table 2 pairwise (p. 10): medium Written−Highlight notable; hard Written−Highlight notable; comprehension checks: written took longer to process (self-report).
- p.11-12 — Discussion transition: effect sizes small overall; framework: engagement happens only when expected benefit > cost; explanation raises benefit of engaging (reveals AI mistake) AND has cost (parse effort); highlight cheap to parse → net benefit; written costly → wash.
- p.19 Study 3 (§7): exploratory, NO pre-registration; goal — push explanation saliency to find floor effect of overreliance; hard task only; 5 AI conditions (prediction, highlight, written, incomplete = highlight stops when AI crosses wall, salient = path turns blue after crossing wall); N=31 new (16 incomplete/15 salient) + 85 each from S1/S2 for prediction/highlight/written = total N=286; power analysis on pilot data.
- pp.20-21 Table 4 (pairwise overreliance diffs, means/95% CI, NO credibility flags since exploratory): Prediction−Incomplete 3.336 CI [1.309, 5.36]; Written−Incomplete 3.205 CI [1.236, 5.38]; Highlight−Incomplete 1.479 CI [−0.490, 3.60]; Prediction−Salient 41.698 CI [5.055, 153.76]; Written−Salient 41.570 CI [5.316, 153.95]; Highlight−Salient 39.816 CI [3.843, 152.03]; Incomplete−Salient 38.232 CI [1.971, 150.90].
- p.21 summary Study 3: salient < all other conditions; NO floor effect — salient condition average overreliance 0%; 'we observe that people will not overrely if they know the AI is wrong' (p. 20-21); caution: N=15, huge CIs.
- p.21 Study 4 (§8, pre-reg https://osf.io/hgz2x): manipulate BENEFIT via monetary bonus, hard task, 2×2 mixed: AI condition between (prediction vs highlight) × bonus within (each participant both halves); Low Bonus $0.01/correct, High Bonus $0.50/correct; one extra incorrect-AI question added; blocked-within design via prospect theory reference point [86] (footnote: not in pre-reg).
- p.23 Table 5 (both notable *): Low−High Bonus 0.93 CI [0.414, 1.46] H3a yes; Prediction−Highlight 2.47 CI [1.72, 3.36] H3b yes (explanation effect replicates with bonuses); N=114 (57/57).
- pp.23-26 Study 5 (§9, pre-registered — osf id truncated in conversion, do not cite link): COG-ED (Cognitive Effort Discounting [94]) measures subjective utility; choose between high-effort prediction-only for fixed Rmax=100 credits and low-effort with-explanation for shifting R (init R1=50), binary search → convergence R6; subjective utility = Rmax − R6 (p. 25-26); N=76 Prolific half/half (2 within-subject comparisons: medium-vs-easy highlight; highlight-vs-written medium); base $4/20 min + credits (100 credits = $0.10 medium, $0.05 easy — income-effect equalization); two Bayesian LMEMs.
- p.27 Table 6: Medium−Easy 16.96 CI [5.22, 28.7]* H4a confirmed; Highlight−Written 18.61 CI [9.51, 27.79]* H5a confirmed — people pay real money to keep explanations exactly where the framework predicts (harder tasks, cheaper-to-parse).
- pp.27-28 — Discussion; Table 7 matrix (p. 28): H1a difficulty↑ overreliance↑; H1b/H1c same easy/medium; H1d&H3b hard ↓; H2a/H2b written→highlight ↓; exploratory salient ↓; H3a bonus low→high ↓.
- p.28 — Reanalysis of prior work through framework: Bansal sentiment task too easy + logical explanations too effortful; Buçinca CFFs work because they RAISE the cost of following the AI; Gonzalez QA open-ended harder task → explanations helped.
- pp.28-29 — Design knobs: manipulate costs (cognitive forcing functions; easy explanations for hard tasks; artificially harder tasks; easier-to-understand explanations) and benefits (monetary reward; stakes; enjoyability; AI design — anthropomorphization inflates perceived benefit).
- pp.29-31 — Limitations: low-stakes maze, high-stakes untested (prospect theory may reshape costs); generative/open-ended tasks; enjoyability confound; uncertain environments; highlight explanations in real systems are INCOMPLETE (patches/phrases ≠ full procedure — their mazes gave full procedure); perfect explanations only (quality untested); SHAP-style explanations indicate biases, not veracity; crowd workers vs practitioners — clinicians in [37] "simply did not have time to engage with feature-based explanations ... requested evidence that the tool had been clinically validated" (p. 31, citing Liao et al.); long-term users absent; NFC mixed; interface micro-choices mattered (progress bar, naming AI, accuracy statement); trust out of scope — placebic explanations raise trust [24], redundant-because compliance [57].
- p.32 — Conclusion quote: "overreliance is not merely an immutable inevitability of cognition but at least, in part, a strategic choice".
- Also from earlier sections: NFC moderation mixed (p. 31 recaps); comprehension: written explanations self-reported more effortful (Study 2).

## For this thesis

- Cost-benefit framework = the theoretical spine the thesis operationalizes for CODE: verification (running tests) is a strategy with cost (time, effort) and benefit (avoiding wrong submission); gate = making benefit legible when cost is low.
- Salient-0%-overreliance (Study 3): if people KNOW the AI is wrong they never overrely — the gate converts suspicion into knowledge; execution output is the maximal-salience evidence (code either fails or passes). Strongest single warrant for execution-based verification.
- Reanalysis of Buçinca/Bansal: interventions work by moving costs/benefits, not by "informing" — reframes the thesis arms: static arm = constant small benefit; adaptive arm = benefit concentrated where confidence low.
- Bonus study (H3a): stakes design precedent — thesis trial incentives map to benefit manipulation; also caution: bonus presence changes effect sizes (crowd-worker findings caveat).
- COG-ED instrument: ready method for measuring subjective utility of verification in thesis discussion / follow-up work.
- Clinicians-want-validation-evidence quote (p. 31): experts asked for independent validation, not explanations — domain-transfer warrant that verification evidence beats explanation supply.
- NOT for: code/LLM (maze task), confidence elicitation, education, per-item adaptive policies.
- Scoring: construct 4 (overreliance + strategic effort allocation, no confidence measures), verif-cost 5 (the framework IS verification-as-cost), code/LLM 0, method 5 (5 pre-registered studies, Bayesian LMEM, saliency ladder, utility elicitation), education 0 = HIGH 14/20.

## Quotes

- "overreliance is not merely an immutable inevitability of cognition but at least, in part, a strategic choice" (p. 32)
- "we observe that people will not overrely if they know the AI is wrong" (pp. 20-21)
- "simply did not have time to engage with feature-based explanations ... requested evidence that the tool had been clinically validated" (p. 31, summarizing [37])
- "explanations are especially beneficial when tasks are hard" (p. 28)

## Evidence-format findings (2026-12-11) — verification-evidence design for benchmark `select_impl`

Used to settle a benchmark design question: the author judged the `test_plan` evidence
(concrete calls + expected values) "too easy — you can just run the test in your head" and
considered replacing it with prose behavioural constraints. The cost-benefit framework says
the opposite: cheap verification is the mechanism, not a flaw.

- Verification-cost parity kills verification: "If it takes roughly as much effort to verify
  an AI's explanation as it does to complete the task manually, then we should expect people
  to sometimes forego verifying the explanation (either by overrelying or by completing the
  task alone)" (p. 3).
- Prediction 1: "As tasks increase in difficulty, there will be greater reductions in
  overreliance with explanations, compared to only getting predictions" (p. 6); supported —
  "overreliance does not change with explanations in easy tasks; and overreliance decreases
  with explanations in hard tasks" (p. 15).
- Prediction 2: "As the effort to understand the explanation decreases, overreliance
  decreases" (p. 7); H2a supported — "as explanations increase in difficulty to understand,
  overreliance on the AI increases" (p. 18). This is the direct warrant AGAINST making
  benchmark evidence harder to parse (prose constraints, invariants, long mental simulation).
- The saliency ladder of Study 2 is a format ladder at fixed content: the same path is shown
  as a highlighted route or as a written sequence of turns (p. 17) — representation, not
  information, moves the cost of verification. `test_plan` (executable) sits at the cheap end,
  prose spec constraints at the expensive end.

### For the benchmark

- Keep concrete, executable evidence; regulate difficulty through the *instance* and through
  non-decisiveness, never through evidence opacity.
- Cost bound for the pilot: evidence must verify far cheaper than solving the task alone
  (p. 3), but not for free, or the static-vs-adaptive effort contrast has no room to appear.

### Quotes

- "explanations that are easier to parse are thus easier to discern when they are correct or
  incorrect" (p. 7)
