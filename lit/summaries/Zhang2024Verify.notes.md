# Zhang2024Verify — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Zhang2024Verify.md` (15 pp ACM layout; body pp. 1-8, refs pp. 8-10, appendices pp. 10-15 — appendix not summarized). ACM italics garble statistics with asterisks (`0*.*89`-style for many, though some render clean) — OR/CI statistics cited in words; only clean-rendering digits page-cited.

## Paper

- Zhang/Buchner/Liu/Butz (LMU Munich + fortiss). "You Can Only Verify When You Know the Answer: Feature-Based Explanations Reduce Overreliance on AI for Easy Decisions, but Not for Hard Ones." MuC '24 (Karlsruhe), pp. 156-170, DOI 10.1145/3670653.3670660. 20 citations (OpenAlex 2026-12-12). bib entry verified correct (title/authors/venue).
- p.1 — Abstract: online experiment N = 200 with task instances covering a wide difficulty range; explanations reduce overreliance for easy decisions, effect vanishes with increasing decision difficulty; for the most difficult decisions explanations might even increase overreliance; feature-based explanations only helpful where users easily know the answer themselves.
- pp.1-2 — Motivates from mixed XAI results; distinguishes *decision difficulty* (constant effort, ambiguous between plausible options) from Vasconcelos's complexity-based difficulty (effort scales but solution findable) — definition matters for the thesis: difficulty ≈ how hard it is to decide, not how much work to verify.
- p.2 — RQ: how does the effect of explanations on overreliance depend on decision difficulty; expected overreliance ↑ with difficulty; expected explanations to help easy, possibly harm hard.
- Related-work roadmap (p.2): Parkes subjective difficulty ↑ reliance; Lu & Yin heuristics from high-confidence observations; Chiang & Yin OOD perceived-hard reliance ↑; Papenmeier perceived AI accuracy depends on where mistakes occur; Cao & Huang longer looks at AI recs on hard tasks without agreement change; Wang & Yin feature explanations help only in high-domain-knowledge task.

## Method

- p.3 — Task: profession classification from short biographies (De-Arteaga BIOS data restricted to five professions: teacher, professor, physician, surgeon, psychologist — same restriction as Liu et al.); logistic regression bag-of-words, test accuracy 0.89; LIME text-highlight explanations (words for/against); interface mimics typical XAI study UI.
- pp.3-4 — Difficulty measure: inter-participant agreement a_T without AI, transformed so 0 = easiest, 1 = random-guess (a_min 0.2); self-rated difficulty rejected as drifting and distracting (footnote p.3: ratings recalibrate during experiment) — methodological warrant for the thesis's per-trial design caution.
- p.4 — Pre-study: 12 volunteers (age 31.1, 5 female/7 male) labeled 30 manually selected wrong-AI biographies (one per profession×gender×author-assessed difficulty); 11 dropped where volunteers matched the AI; preliminary scores → 14 instances kept for even coverage.
- p.4 — Main study: Prolific between-subject (with vs without explanations), native English US/UK/Canada, degree required; labeling phase 10 decisions without AI (drives final difficulty scores), trial phase 20 with AI: the 14 wrong-AI instances (5-9 per participant, resampled) + 14 correct-AI instances to set experienced AI accuracy 73.7%; no feedback, accuracy not disclosed.
- p.5 — Analysis: mixed-effects logistic regressions, random intercepts+slopes, controls (gender, age, education, ML knowledge, AI attitude); likelihood-ratio tests; significance level p<.05.

## Results

- p.5 — Sample: 237 completed (June 2023); 34 failed attention, 3 too fast; N = 200: 97 explanations, 103 none; mean age 39.3; 100 female 100 male.
- p.5 — Final difficulty scores range 0.1 to 0.66 (concentrated 0.4-0.5); each score from ~128 participants; each item answered by ~71 participants per both conditions.
- p.5 — Agreement with wrong AI: significant main effects of decision difficulty (enormous OR, words only) and explanation — explanations overall INCREASED agreement with wrong AI; difficulty×explanation interaction significant: with explanations agreement rises faster with difficulty; for easiest decisions agreement lower with explanations, for hardest higher.
- p.5-6 — Clusters easy (< 0.25), medium (0.25-0.5), hard (> 0.5): estimated marginal means confirm explanations reduce agreement for easy, increase for hard; BOTH explanation conditions still higher agreement than no-AI at every difficulty — any AI advice induces overreliance everywhere; no significant difference of increases vs no-AI.
- p.6 — Accuracy on wrong-AI items: explanation main effect significant (lower accuracy with explanations); interaction visible but NOT significant (words); accuracy higher with explanations on easy, converges to equal on hard; accuracy below no-AI at all difficulties.
- pp.6-7 — Self-rated consideration of AI (exit survey, 91 of 200): thinking about the AI recommendation unaffected by difficulty and explanation; rejecters considered agreeing slightly more with explanations (weak at ten-percent level); complementary question null — subjective responses "mostly unaffected": "All of this appears to happen unconsciously" (quote p. 7).
- p.7 — Summary section: AI recs induced overreliance even for the easiest decisions; explanations reduced it there but never eliminated; effect fades to zero (or reversal) as difficulty rises.
- p.8 — Discussion: consistent with Fok & Weld verifiability theory — explanations help exactly where the user can verify because they already know the answer; hard decisions lack a reference to verify against; content-moderation-style easy-high-volume supervision is the viable application; for tough domains "other approaches than explaining the mechanisms behind AI recommendations may be necessary" (quote p. 8); Miller's hypothesis-driven alternative without recommendations mentioned.
- p.8 — Conclusion: explanations useful for automating easy high-volume decisions under human supervision; not for augmentation of hard decisions.

## For this thesis

- Title-level claim usable as chapter's difficulty-interaction anchor: explanations only work where verification is already possible — the exact logic of the thesis's execution-evidence gate (verification must be possible, and for hard items possible *without* already knowing the answer — which is precisely what running code provides).
- Converges with Vasconcelos rather than contradicting: Vasconcelos = explanations help hard tasks when they make verification CHEAP/salient; Zhang = help easy tasks where verification is already trivial; jointly: effect = f(verifiability), not f(difficulty) — nice synthesis sentence available for 2.3.4.
- Their difficulty measure = inter-participant agreement (behavioral), self-report rejected due to drift (footnote p.3) — direct methodological precedent for the thesis's per-trial elicitation design and for treating difficulty vs confidence as distinct constructs.
- "Happens unconsciously" (subjective measures flat while behavior shifts) — reinforces Poursabzi/Chen: self-report is not the lever; behavior-outcome measures are; caution for confidence self-report interpretation in RQ3.
- Their instances' difficulty range 0.1-0.66 with hard tail thin — analogue of the thesis's need to seed the benchmark with genuinely ambiguous items; the 'easy but wrong AI' pilot stratum mirrors their easy cluster where explanations helped.
- Not for: LLMs, code, education, adaptive policy, verification TIME.

Scoring plan: construct 5 (overreliance × difficulty × verifiability, the gate's exact moderating structure), verif-cost 4 (verifiability as the causal mechanism, Fok-Weld framing), code/LLM 0, method 4 (n=200, mixed models, controlled instance selection; single task family caps at 4), education 0 = HIGH 13/20.

## Evidence-format findings (2026-12-11) — verification-evidence design for benchmark `select_impl`

- Verification needs a pre-existing answer: "for easy decisions, explanations can reduce
  overreliance, likely because users can easily make the decision themselves and hence verify
  the AI using the explanations" (p. 8). Evidence cannot substitute for competence.
- Difficulty dissolves the effect: "With increasing decision difficulty, this positive effect
  of explanations became smaller and disappeared entirely for the most difficult decisions"
  (p. 7). Consequence for the benchmark: evidence type is a weak lever inside a difficulty
  stratum; difficulty itself is the strong one.
- Their reconciliation of the Vasconcelos/Zhang disagreement on direction: Vasconcelos varies
  task complexity so that verification cost changes with it, while Zhang varies instance
  difficulty at fixed explanation cost (p. 2). Useful for §2.4: "task difficulty" and
  "verification cost" are separate axes and the corpus conflates them.
- Instance-selection method worth copying: instances kept only where the AI is (1) wrong and
  (2) different from what the participant would decide alone (p. 3) — maps onto the seeded
  perturbed recommendations; and difficulty is MEASURED, not labelled — preliminary decision
  difficulty scores from a volunteer labelling panel, then 14 of 19 instances chosen for even
  coverage of the score range (p. 4). The benchmark currently assigns `difficulty` by blind
  annotator rating; this is a precedent for measuring it instead.

### Quotes

- "You can only verify when you know the answer" (title, p. 1)
