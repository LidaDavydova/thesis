# AsConfidenceAligns — reading notes

(p.1) Li, Yang, Liao, Zhang, Lee (NUS + Microsoft Research). arXiv 2501.12868v1 [cs.HC] 22 Jan 2025; formatted for CHI '25 (Yokohama). Randomized behavioral experiment N=270: users' self-confidence ALIGNS with AI confidence; alignment persists after AI ceases involvement; alignment degrades self-confidence calibration; real-time correctness feedback reduces degree of alignment.
(p.1-2) Frame: complementary collaboration needs calibrated confidence of BOTH parties (delegation by relative uncertainty, refs [43,46,47,60,73]). If human self-confidence drifts to AI confidence without capability change -> miscalibration undermines appropriate reliance AND makes delegation optimization meaningless (which party excels becomes unclear).
(p.2) Contributions: (1) shows AI-confidence->self-confidence influence during and after collaboration; (2) reveals calibration consequences for decision efficacy; (3) extends theories of human-AI confidence interaction; (4) design implications.
(p.2-3) Related: 3 paradigms AI-as-advisor (AI-assisted DM, human final), AI-as-peer (aggregation e.g. take higher-confidence suggestion), AI-as-decision-maker under supervision (human intervenes on anomalies only). AI confidence = case-wise uncertainty indicator vs accuracy = overall. Human self-confidence tied to metacognition/self-monitoring [33,35]. Chong et al. [17]: positive post-task feedback raises self-confidence, negative lowers; AI accuracy deterioration lowers human self-confidence via joint errors + feedback. Self-confidence governs acceptance of AI predictions: accept more when own confidence LOW [17]. Ma et al. [47]: cognitive interventions/rewards/real-time feedback to calibrate self-confidence.
(p.3-4) Confidence alignment literature (human-human): dyadic verbal convergence [22]; Bang et al. [5] cooperative psychophysical tasks, group confidence more similar, irrespective of baseline accuracy; [57] alignment persists into individual tasks after interaction; mechanism = imitation (unconscious behavioral imitation in common situations; intentional adaptation in cooperative settings).
(p.4) RQ1: effect of AI confidence on human self-confidence, degree of alignment; RQ1.1 paradigms moderation; RQ1.2 real-time feedback moderation; RQ2: effect of alignment on self-confidence calibration + consequences; RQ3: in AI-as-advisor, how much does human confidence in FINAL joint decision align with AI confidence.
(p.4) CASA theory justification: social heuristics triggered by computer social cues -> imitation of AI.
(p.4-5) Method: online randomized, mixed design; US participants via CloudResearch Connect; IRB NUS School of Computing; gender balanced; 270 unique after exclusions, 45/condition; 51.1% female, Mage 36.6 SD 9.4, 62.2% >= bachelor; $6 base + up to $6 bonus ($2 per stage >90% accuracy), expected 30 min.
(p.5) Task: income prediction >$50k from Adult Income (UCI, 48,842 instances, 14 attributes; 8 shown: age, education years, work class, occupation, marital status, gender, race, hours/week). Random Forest trained on 2/3, tasks from held-out 1/3; RF conditional probability used directly as AI confidence.
(p.6) Stage 2: 40 questions manually selected so AI accuracy = 80% (32/40) and mean AI confidence 80.40% SD 9.64% -> AI ~well-calibrated on those items. Advisor: initial decision+confidence (self-confidence measure), then AI pred+conf shown, then FINAL decision+confidence (confidence in joint decision) -> two slider reports per task. Peer: highest-confidence rule aggregation (ties random), final shown. Supervisor: human pred+confidence measured but NOT part of decision; final = AI automatically. Feedback condition: per-question correctness feedback for own/AI/final decisions.
(p.6) Stage 3: 40 fresh questions, independent, same settings as stage 1 -> detects persistent effect. End-of-study stage-accuracy feedback + bonus always.
(p.7) Interface Vue.js + MySQL, Qualtrics for consent/tutorial. Measures: stage self-confidence = mean reported; ALIGNMENT = |C_Human - C_AI| per stage (C_AI=80.40%), smaller = more aligned; calibration = ECE with M=4 equal-width bins (Eq.1, following [25,47]); inappropriate reliance: advisor over-reliance = human first correct & AI wrong & final wrong; under-reliance = human first wrong & AI correct & final wrong; peer: over-reliance on AI / on human analogous for the aggregation mechanism; efficacy = joint final accuracy stage 2. Supervisor paradigm excluded from consequence analysis (accuracy constant 80%).
(p.7-8) RQ3 measure: |mean final-decision confidence - AI confidence| in advisor condition. Baseline human accuracy 63.85% SD 5.32% across 120 tasks without AI (p.8).
(p.8) RQ1 analysis: repeated-measures ANOVA, stage within, paradigm x feedback between, DV = absolute confidence difference.
(p.9) RQ1: RM-ANOVA sphericity violated (W=0.926, chi2=20.189, p<.001), Huynh-Feldt; stage effect F(1.875,495.024)=45.181 p<.001 partial eta2=0.146. Holm-Bonferroni: |diff| stage2 < stage1 (t=-9.142, p<.001, d=-0.421); stage3 < stage1 (t=-5.901, d=-0.297) but stage3 > stage2 (t=3.138, p=.002, d=0.124) -> ALIGNMENT during collaboration, PARTIALLY PERSISTS after.
(p.9) Stage x feedback interaction F(1.875,495.024)=3.855 p=.024 partial eta2=.014. WITHOUT feedback: s2<s1 (d=-0.527), s3<s1 (d=-0.410), s2 vs s3 n.s. (p=.195) -> persistence intact. WITH feedback: s2<s1 (d=-0.315) but s1 vs s3 n.s. (p=.092), s2 vs s3 n.s. (p=.159) -> real-time feedback DISSOLVES the alignment (both during-continuation and persistence). RQ1.2 answer.
(p.9) RQ1.1: NO main effect or interaction of paradigms (F(2,264)=0.514 p=.599); feedback main effect n.s. too. Alignment magnitude same across advisor/peer/supervisor.
(p.9) Exclusion of irrelevant causes: accuracy constant across stages (RM-ANOVA on accuracy F(2,528)=0.135 p=.874) -> no learning effect; accuracy uncorrelated with |diff| at s2 (r=-.071 p=.242) s3 (r=-.058 p=.339); Fig.6 shows bidirectional movement (high-confidence participants down, low-confidence up) -> not AI simply boosting confidence.
(p.10) RQ2 typology vs AI confidence 80.40%: type A overconfident & >AI; B overconfident but <AI; C underconfident but >AI; D underconfident & <AI. Stage2 counts: A=25, B=201, C=0, D=44; stage3: A=29, B=194, C=0, D=47 -> 3/4 of participants are type B: the alignment-during-collaboration direction WORSENS their calibration.
(p.10-11) Partial correlations (controlling accuracy) ECE vs |diff|: A r=+0.985 (s2) / +0.952 (s3) — wait sign convention: smaller ECE = better calibration. For B (majority) NEGATIVE r=-0.797/-0.722 means MORE alignment (larger |diff|? no—) NOTE for summary: paper states conclusion — for type B (overconfident, less confident than AI) alignment DEGRADES calibration; for type D and A alignment CAN improve calibration. Type D r=+0.313 (s2, p=.041) / +0.379 (s3, p=.009).
(p.11) Calibration disrupted overall: accuracy~self-confidence correlation significant at s1 (r=0.172 p=.005), GONE at s2 (r=.058 p=.342) and s3 (r=.025 p=.688).
(p.11) Consequences (advisor condition): ECE +under-reliance r=0.335 p=.001; ECE -over-reliance r=-0.234 p=.027; ECE -final joint accuracy r=-0.215 p=.042. Peer condition: ECE +mechanism over-reliance on AI r=0.333 p=.001; ECE +over-reliance on human r=0.573 p<.001; ECE -final accuracy r=-0.425 p<.001. -> poor self-calibration impairs appropriate reliance of BOTH human and mechanism.

## Pages 12-16 (RQ3 detail, discussion, limitations, refs)

- p.11-12 (RQ3, advisor paradigm): repeated-measures ANOVA on |C_final_joint − AI|:
  F(1,88)=49.234 p<.001 η²=.229 — diff(final joint conf, AI) M=2.975 SD=3.838 <<
  diff(initial self-conf, AI) M=7.936 SD=5.211; feedback main effect F=1.017 p=.316
  n.s., interaction F=3.150 p=.079 n.s. Second ANOVA: when final decision AGREED with
  AI, |diff| M=3.282 SD=3.825 < when disagreed M=6.823 SD=7.154, F(1,88)=23.860 p<.001
  η²=.088; feedback n.s. (F=3.242 p=.075; interaction F=0.039 p=.843). Agreement rates
  across all tasks: first+final both agree with AI 69.056%; first disagreed→final
  agreed 19.056%; final disagreed 11.888%.
- p.13 §6.2 resolves the type-B sign question definitively: for the deteriorated ones
  alignment moved self-confidence closer to AI but AWAY from their accuracy; for the
  improved ones closer to BOTH. Majority type B (overconfident, below AI) → alignment
  raised confidence away from accuracy → calibration worsened; hence s2/s3 accuracy⊥
  confidence. Type A/C would dominate when AI accuracy+confidence are lower — then
  alignment could IMPROVE calibration by reducing overconfidence.
- p.11-13 consequences mechanism: advisor — worse calibration → adopt AI's CORRECT
  predictions less often → more errors (higher self-conf → rely on own decision [17]);
  also lower over-reliance (adopt AI's incorrect less). Peer — worse calibration →
  mechanism adopts the incorrect side more (over-reliance on AI r=.333 p=.001, on human
  r=.573 p<.001) → complementary performance lost, joint accuracy drops (r=−.425).
- p.13 §6.3: confidence in the JOINT final decision (a metacognitive judgment about
  one's assisted-deciding ability [71]) is itself pulled toward AI confidence, more so
  when the final decision agrees with AI. Novel dependent variable vs prior work [17,47].
- p.13 §6.4 design implications: systems showing AI confidence must consider its effect
  on human self-confidence (adverse: miscalibration → inappropriate reliance); real-time
  feedback mitigates → surface human-capability cues (accuracy feedback, social
  transparency [19]); tailoring: assign lower-confidence AI to overconfident users to
  calibrate them; confidence-alignment as intervention tool for metacognitive deficits.
- p.13-14 limitations (authors): low-risk income task (generalize? high-risk/specialist
  tasks [14,59] unknown); many trials → learning-effect risk (tutorial + preliminary
  analyses mitigate); difficulty not controlled within stages; AI shows NUMERIC
  confidence only, not LLM verbal uncertainty [69]; AI accuracy fixed at 80% (lower AI
  accuracy could change alignment); CONFOUND admitted: majority below AI so alignment =
  upward move; peer-motivation alternative mechanism not separable statistically; most
  participants fairly accurate → mostly agree with AI.
- p.14 future: imperfect (over/under-confident) AI confidence; perceived AI calibration
  [43]; trait self-confidence [57]; language-level uncertainty alignment with LLMs.
- p.15-16 references — snowball candidates: [5] Bang et al. 2017 Nature Human Behaviour
  «Confidence matching in group decision-making»; [57] Pescetelli & Yeung 2022
  Collective Intelligence «Benefits of spontaneous confidence alignment between dyads»
  (DOI 10.1177/26339137221126915); [47] Ma et al. 2024 CHI «Are You Really Sure?»
  self-confidence calibration in AI-assisted decision making (VERY close to our §2.4/2.5
  — high priority); [46] Ma et al. 2023 CHI «Who should I trust» correctness-likelihood
  trust; [17] Chong et al. 2022 Computers in Human Behavior «Human confidence in AI and
  in themselves»; [73] Zhang, Liao, Bellamy 2020 FAT (already seen via He2023);
  [43] Li et al. 2024 arXiv 2402.07632 «Overconfident and Unconfident AI Hinder
  Human-AI Collaboration» (same group, preprint); [56] Pescetelli & Yeung 2021 JEP:G
  decision confidence in advice-taking; [69] Xiong et al. 2023 arXiv 2306.13063 LLM
  uncertainty elicitation.
- Publication state: preprint header is CHI '25 (Apr 26-May 1, Yokohama) with DOI
  placeholder nnnnnnn → ACM-side record 10.1145/3706598.3713336 (from readings.md) must
  be CrossRef-verified; if it resolves, cite published version + eprint 2501.12868.
