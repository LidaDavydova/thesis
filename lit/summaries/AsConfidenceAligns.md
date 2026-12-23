# AsConfidenceAligns

| Field | Value |
|---|---|
| Key | `AsConfidenceAligns` |
| Authors | Jingshu Li, Yitian Yang, Q. Vera Liao, Junti Zhang, Yi-Chieh Lee |
| Venue | CHI 2025 (CrossRef, published 2025-04-25; read as arXiv preprint 2501.12868) |
| Rank | CORE A* conference (CHI) |
| Citations | 108 (OpenAlex, 2026-12-23); CrossRef records 45 |
| Section | 2.5 |
| Tier | 1 — read in full |

## Contribution

Three experiments-style studies (one 2×3 mixed design, N=270) establishing **confidence
alignment** as a mechanism: users' self-confidence moves toward a displayed AI
confidence, persists after the AI leaves, and — for the majority of users whose
confidence sits below the AI's — drags self-calibration *away* from accuracy. Real-time
correctness feedback dissipates the alignment. This is the direct mechanism behind the
thesis premise that a recommendation card showing model confidence is itself a
confidence intervention on the user.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Human self-confidence and its calibration under displayed AI confidence — exactly the §2.5 construct the pilot gates on (pp. 9-13) |
| Verification-as-cost | 2 | Measures reliance and ECE, not verification effort; only the feedback-mitigation channel touches what an evidence panel could do (pp. 9, 13) |
| Code/LLM context | 1 | Adult Income prediction with a random forest, numeric confidence; no code, no LLM (pp. 4-5) |
| Experimental method | 5 | 2 (feedback) × 3 (paradigm) between + 3-stage within, N=270 balanced cells, RM-ANOVA with Huynh-Feldt, effect sizes reported (pp. 5-9) |
| Education relevance | 2 | Metacognition framing and an alignment-as-intervention suggestion, no learners or pedagogy (p. 13) |

**15/20 — HIGH.** RQ link: strongest single source for RQ-relevant §2.5 — it shows the
independent variable our recommendation card manipulates (displayed AI confidence)
systematically distorts the gating variable (user self-confidence), and gives feedback of
correctness as the tested mitigation, which is the function our evidence panel claims.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | 2 (real-time correctness feedback) × 3 (paradigm: advisor / peer with highest-confidence rule / supervisor) between-subjects; 3 stages within (independent → collaborate → independent), 40 items per stage |
| Participants | N=270 CloudResearch Connect, 45 per cell, 51.1% female, Mage 36.6 SD 9.4 (p. 5) |
| Task | Adult Income binary prediction, Random Forest (p. 5); stage-2 items curated to AI accuracy 80% (32 of 40 correct) with AI mean confidence 80.40% SD 9.64% — near-calibrated AI (p. 6) |
| DVs | Alignment \|C_Human − 80.40%\| per stage; calibration ECE (M=4 bins); over-/under-reliance per paradigm; joint efficacy; final-decision confidence (pp. 5-7) |
| Baseline | Human independent accuracy 63.85% SD 5.32% — below the AI (p. 8) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Alignment present and persistent | stage effect F(1.875,495.024)=45.181 p<.001 η²ₚ=.146; stage3 still worse than stage1 (d=0.124, p=.002) | 9 |
| Feedback dissolves persistence | stage×feedback F=3.855 p=.024; with feedback stage1 vs stage3 n.s. (p=.092) | 9 |
| Paradigm irrelevant | F(2,264)=0.514 p=.599 | 9 |
| No learning, alignment not a boost | accuracy flat F(2,528)=0.135 p=.874; accuracy ⊥ \|diff\| (r=−.071, −.058) | 9 |
| Type split vs AI 80.40 | stage2 A=25, B=201, C=0, D=44; stage3 A=29, B=194, C=0, D=47 — type B is the majority (201 out of 270) | 10 |
| Alignment worsens calibration for type B | partial r (controlling accuracy) ECE↔\|diff\|: A +.985/+.952, B −.797/−.722, D +.313/.379 | 10 |
| Accuracy-confidence link breaks | r=.172 (p=.005) stage1 → .058/.025 n.s. stages 2-3 | 11 |
| Consequences (advisor) | ECE↔under-reliance r=.335 p=.001; ECE↔over-reliance r=−.234 p=.027; ECE↔joint accuracy r=−.215 p=.042 | 12 |
| Consequences (peer) | ECE↔mechanism over-reliance on AI r=.333, on human r=.573, joint accuracy r=−.425 p<.001 | 12 |
| Final confidence pulled to AI | \|final-joint − AI\| M 2.975 vs \|initial-self − AI\| M 7.936, F(1,88)=49.234 p<.001 η²ₚ=.229 | 12 |
| Agreement deepens pull | final-agree-with-AI \|diff\| M 3.282 < disagree M 6.823, F(1,88)=23.860 p<.001 | 12 |

## Quotes

> "the phenomenon of human self-confidence aligning with AI confidence is commonly
> present in human-AI decision making, and it can persist even after AI ceases to be
> involved" (p. 14)

> "assigning AIs with lower confidence levels to overconfident participants can help
> calibrate their confidence" (p. 13)

> "the presence of real-time correctness feedback of decisions reduced the degree of
> alignment" (p. 1)

## Limitations

Authors' own (pp. 13-14): low-risk income task; 120 trials invite learning effects;
difficulty uncontrolled within stages; **numeric confidence only — LLM verbal
uncertainty untested**; AI fixed at 80% accuracy, so the type-B majority is partly a
design choice; **admitted confound — most participants sat below the AI, so alignment is
an upward move and peer-motivation cannot be separated**; fairly accurate participants →
mostly agreement.

Not admitted, opening for the thesis: ECE with M=4 bins over 40-item stages is coarse;
the type-asymmetry conclusion (alignment helps only if the AI is *below* you) is
demonstrated on one calibration point (80%), never varied — a study with per-participant
AI-confidence sweeps is the obvious next experiment and is close to what the pilot's
adaptive arm implicitly does by withholding evidence when confidence is high.

## Takeaway

For §2.5: displayed AI confidence is not information-neutral — it anchors the user's own
confidence, and with a near-calibrated confident AI this anchoring **degrades** the
metacognitive signal a confidence-gated system depends on. Two design mandates follow for
the thesis: (i) the recommendation card should not lean on a raw confidence number, or
should pair it with correctness feedback; (ii) confidence gating must assume the gating
signal itself was contaminated in any condition that displayed model confidence — an
argument for the `none` baseline. The feedback-mitigation result (p. 9) is direct support
for verification-contingent feedback (the evidence panel) as the repair channel, and the
type-B asymmetry echoes `He2023Knowing`'s asymmetric-tutorial warning: one intervention
helps one confidence stratum while harming another.

## Snowball

Backward: Bang et al. 2017 *Nature Human Behaviour* «Confidence matching in group
decision-making»; Pescetelli & Yeung 2022 *Collective Intelligence*; **Ma et al. 2024
CHI «Are You Really Sure?» (self-confidence calibration in AI-assisted decision making —
very close to §2.4/2.5, high priority)**; Ma et al. 2023 CHI «Who should I trust»; Chong
et al. 2022 *Computers in Human Behavior*; Li et al. 2024 arXiv:2402.07632 (same group,
over/under-confident AI); Xiong et al. 2023 arXiv:2306.13063 (LLM uncertainty).
Forward: 108 OpenAlex citations to triage later.
