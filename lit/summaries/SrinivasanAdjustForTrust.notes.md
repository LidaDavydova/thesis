# SrinivasanAdjustForTrust — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/SrinivasanAdjustForTrust.md` (18 pp IUI '26 layout: body pp. 1-13, refs pp. 13-15, appendices pp. 15-18). ACM italics obfuscate many statistics (`0*.*796`) — such numbers NOT citable; clean digits listed below verified on cited pages.

## Paper

- Srinivasan, Tejas and Thomason, Jesse (USC). "Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance." IUI '26, March 23-26 2026, Paphos, Cyprus, 18 pp. DOI 10.1145/3742413.3789136. arXiv 2502.13321v2 [cs.HC] 26 Jan 2026. 22 citations (OpenAlex 2026-12-12). Bib entry matches PDF title exactly ("AI Assistance"). Status table had a typo "AI Assistants" — fixed.
- p.1 — Abstract: trust-adaptive interventions; supporting explanations at low trust + counter-explanations at high trust yield up to 38% reduction in inappropriate reliance and 20% decision-accuracy improvement; forced pauses reduce over-reliance. Intro p.1 doctor stats: when trust high doctors accept 26% of AI misdiagnoses vs 8% at lower trust (over-reliance); at low trust they reject correct AI diagnoses 68% vs 40% (under-reliance).
- p.2 — Setting: user solves sequence of N=30 problems, three stages per problem: independent decision → revision after AI advice with confidence shown ∈[50%, 100%] → accuracy revealed + trust in AI reported 0-10 integer (Figure 2 p. 3). Ground truth revealed to user every trial (footnote: assumes both parties observe ground truth). "User trust" for trial t = report at end of t−1.
- p.3-4 — Tasks: ARC science questions filtered to 39 two-option items (p. 4); Diagnosis from DDXPlus: 55 cases over eleven conditions, four options (p. 4). Simulated AI: calibrated (accuracy 71%) vs overconfident (64%) variants; settings ArcC, ArcO, DiagC (p. 4). Prolific UK/US ≥99% approval; ARC participants undergrad+ achieve 67% without AI; doctors 74% without advice; ARC pay $1.0+$0.10/correct (≈$12/h, median 15 min, appendix p. 15); 30 users/condition ARC, 20/condition Diagnosis; exclusion: initial accuracy near chance 25% (p. 4).
- p.5 — Metrics on disagreement trials only: Switch Rate; Over-Reliance (switched to wrong AI); Under-Reliance (did not switch away from correct-AI); later Total Inappropriate Reliance = sum, Final Decision Accuracy.

## §5 preliminary study (pp. 5-6)

- Trust↔Switch Rate strong correlation across settings; trust↔Over-Reliance positive; trust↔Under-Reliance strongly negative; all significant (digits obfuscated in conversion: "0*.*796–0*.*949", "0*.*500–0*.*780", "−0*.*903 to −0*.*742", "𝑝<* 0*.*001" — cite in WORDS only). Conclusion: extreme trust acts as cognitive bias producing inappropriate reliance of opposite kinds.

## §6 supporting explanations (pp. 6-7)

- GPT-4o 3-4-sentence supporting explanations per option, manually reviewed; shown only when trust ≤4 (threshold 5/10 stated "shown whenever the user's trust level is at 4 or lower", p. 6); 15-second delay before final decision to force reading (p. 6).
- Results (p. 7, clean digits): on low-trust interactions 13-31% reduction in Under-Reliance, 9-38% reduction in Total Inappropriate Reliance, 10-19% improvement in Final Decision Accuracy; clustered bootstrap significance majority significant. Always-shown condition: no such gains, WORSENS accuracy in Diagnosis; in ArcC showing always INCREASES under-reliance at low trust (misleading-explanation exposure account). Largest gains in ArcO — explanations offset AI miscalibration.

## §7 counter-explanations (pp. 7-8)

- GPT-4o 1-2 reasons why the AI prediction might be incorrect, hedged phrasing; shown only when trust above 8/10 threshold (p. 7).
- Results (p. 8, clean digits): at high trust 10–23% reduction Over-Reliance, 19–36% reduction Total Inappropriate Reliance, 8–20% improvement accuracy, all significant at p<0.05 (en-dashes as rendered); always-shown weaker; in ArcO always-shown users perform uniformly worse at high trust.

## §8 combination (pp. 8-9)

- Supporting when trust <5 AND counter when trust >8 in one study (ArcC, DiagC only, budget): combined condition highest Final Decision Accuracy and lowest Total Inappropriate Reliance in both settings; two interventions do not interfere (p. 9).

## §9 deceleration (p. 9)

- "The AI is thinking..." 10-second delay before prediction at low trust: does NOT reduce under-reliance, no accuracy gain (H9 rejected). Forced 10-second pause after advice revealed before deciding at high trust: improves Total Inappropriate Reliance and Final Decision Accuracy (H10); extends Buçinca — cognitive forcing useful specifically against high-trust over-reliance.

## §10 LLM assistant (pp. 10-11)

- LLaMA-3.1-8B on ARC; self-consistency: 10 chain-of-thought rationale-prediction pairs, majority answer = prediction, frequency = confidence (p. 10); more calibrated than asked-confidence prompting (p. 10). Trust-adaptive: low trust → show a CoT rationale supporting prediction; high trust → show rationale for the OTHER answer if present among the 10 (p. 10). 30 participants per condition, N=60 (p. 10).
- Table 1 (p. 11, clean): decision accuracy 58.4% → 67.8%; Under-Reliance 83.5% → 68.2%; Over-Reliance 65.1% → 44.4%; Total Inappropriate Reliance 56.4% → 42.4%. H11 validated: trust signal alone lets an LLM assistant improve collaboration.

## §11 can trust be modeled? (pp. 11-12)

- Heuristics AIAcc5, CapabilityDiff, SmoothOutcomes, SmoothConfs + linear TrustModel (train 45 sessions/1350 interactions, test 30/900). Test correlations reach at most about 0.51 (Table 2 p. 11: max test corr 0.509 TrustEffectModel; clean digits); low/high-trust detection F1 at most 0.5 (digit obfuscated "≤ 0*.*5" — cite in words). Surface interaction features insufficient — trust estimation hard.

## Discussion (pp. 11-12)

- Feedback assumption: both parties see ground truth each trial — often fails in the real world; users may update trust from own confidence instead.
- "Is all inappropriate reliance equally bad?" — Total Inappropriate Reliance treats under- and over-reliance as equally bad; liability asymmetries suggest a balancing utility function / reward for intervention policy (p. 12).
- Selective transparency: extends progressive/on-demand transparency line by conditioning transparency on trust level; urges context-tailored deployment (p. 12).
- Ethics: interventions not manipulation; recommend disclosing trust modeling (p. 12).

## Limitations (p. 12)

- Mostly simulated AI (for accuracy/calibration control, echoing Buçinca/Dhuliawala); simulated AI can contradict itself on near-identical problems; Prolific motivation misalignment; US/UK English only; small samples (financial limits, doctors scarce); confound checks: asking for trust reports does not change reliance (Table 3 p. 17), AI experience does not change reliance (Tables 4-5 p. 17).
- Between-subjects only by design ("same user cannot be subjected to multiple conditions without introducing interaction effects", footnote p. 6).
- Macro-aggregation (per-user) appendix shows same trends but very few users pass ≥3-interaction filters in trust subsets (pp. 16-17).

## For this thesis

- Closest adaptive-policy neighbour to the thesis design: gates WHAT the assistant reveals on a per-trial dynamic self-report (trust), thresholds ≤4 / ≥8 on 0-10 — structural twin of the confidence gate in 2.3.3 and direct comparator for the escalation-rule design (O1).
- Signal contrast for 2.5: they gate on trust in the AI; the thesis gates on confidence in own answer — different construct; §11 shows interaction-derived trust proxies are weak (F1 ≤ 0.5), supporting explicit self-report as the gate signal.
- Feedback premise: their setup assumes ground truth revealed every trial; in intro-Python code execution supplies exactly that signal FOR FREE — the thesis moves the evidence into the interface instead of assuming it, and prices its use (RQ2).
- Asymmetry point (§12): inappropriate-reliance components are not equally bad; thesis treats over/under asymmetric costs via task-level outcomes (pass/fail), not a utility function — cite as the utility-function framing the thesis sidesteps by measurement.
- Their interventions deliver MORE TEXT (support/counter rationales) or friction (pauses); none delivers execution evidence — differentiator line for the synthesis: content-adaptive vs evidence-adaptive support.
- Doctor numbers (26/8% over; 68/40% under, p.1) are strong expert-population evidence for 2.2/2.3.3 (experts not immune).
- Deceleration split (fake thinking useless; forced pause helps at high trust) — nuance for 2.3.2 friction discussion, echoes Bo2025 friction≠quality.
- Not for: verification TIME measurement, code-generation tasks, education populations, calibration of own-confidence.

## Scoring plan

construct 4, verif-cost 4, code/LLM 2, method 3, education 0 = HIGH 13/20. Method capped at 3: between-subject 20-30/cell, interaction-level aggregation with acknowledged dependence, mostly simulated AI.

## Snowball

- In bib already: Lee & See 2004 [41], Buçinca 2021 [6], Bansal 2021 [3], Schemmer2023Appropriate [50=Appropriate Reliance conceptualization IUI? ref 50 "Schemmer"? — actually [50] is 'Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations' by Schemmer et al. IUI 2023 = bib key Schemmer2023Appropriate ✓], Ma et al. self-confidence calibration CHI 2024 [45] — NOT in bib (candidate! Ma2024 in bib is a different paper 'How to Teach Programming...'), Yin et al. 2019 [70], Zhang Liao Bellamy 2020 [71], Si et al. convincingly wrong NAACL 2024 [61], Wang & Yin 2021 [66], Kim et al. uncertainty expression FAccT 2024 [37], Swaroop overreliance-rate personalization IUI 2025 [64], Bhatt personalized decision support policies AAAI 2025 [5], Dhuliawala diachronic trust EMNLP 2023 [19], Buçinca offline RL 2024 [7].
- Forward: OpenAlex citing list not run (2026 paper, few links).
