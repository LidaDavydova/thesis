# Bansal2021 — reading notes (page-tagged)

Read 2026-12-11 from `lit/converted/Bansal2021.md` (16 pp., full text incl. §7; references not annotated).

## Framing

- p.1 — Abstract: explainability motivation tested; research question whether explanations produce *complementary performance* (team > max(human, AI)); AI accuracy set comparable to human; three datasets; finding: complementary gains came from AI augmentation but "explanations increased the chance that humans will accept the AI's recommendation, regardless of its correctness" (p.1).
- p.2 — Figure 1 framing: prior work tested explanations where AI ≫ human (no room for complementarity); this study matches AI accuracy to human accuracy.
- p.3 — Contributions: (1) prior XAI team studies never observed complementarity (their Table 1); (2) new setup, 1626 users, 3 tasks; (3) complementary performance observed in every teaming condition; (4) explanations produced no significant gain over showing AI confidence alone; explanations raised accuracy when AI correct, lowered it when AI wrong.
- p.4 — Table 1 numbers (human/AI/team, all non-complementary in prior work): deceptive review 51.1%/87.0%/74.6%; income category 54.6%/86.3%/74.0%; quiz bowl "AI outperforms top trivia players"; house price $331k/$200k/$232k (error, lower better).

## Design

- p.4-5 — Pilot (Beer sentiment, between-subject, 3 conditions × 50 MTurk workers): prediction+confidence vs Explain-Top-1 vs Explain-Top-2 (inline-highlight saliency). Pilot findings: no significant accuracy change from explanations; Top-1 > Top-2 overall; explanations increased reliance on incorrect recommendations (better when AI correct, worse when wrong); Top-2 less prone to over-reliance because it presents the alternative class; workers wanted higher-quality explanations.
- p.5 — Adaptive Explanation strategy: switch Top-1→Top-2 when AI confidence is below a task threshold ("an efficient assistant divulges more information … only when it is unsure"); expert-generated explanations added as quality upper bound.
- p.5 — Hypotheses H1–H4; baselines: unassisted Human, Team(Conf) = recommendation + confidence, no explanation.
- p.5-6 — Sentiment: fine-tuned RoBERTa (AllenNLP); LIME explanations after an explainer-comparison study; isotonic post-hoc calibration because RoBERTa confidence poorly calibrated; 50 study items per dataset; AI accuracy fixed at 84% ≈ human (Beer 87%, Amzbook 85%); adaptive threshold = median confidence (Beer 89.2%, Amzbook 88.9%), yielding 18 correct + 7 incorrect items explained Top-2.
- p.6-7 — LSAT logical reasoning: RoBERTa fine-tuned on ReClor; 20 items; AI 65% ≈ human 67%; no viable automatic explanations → expert explanations (condensed prep-book explanations + hand-written arguments for wrong options).
- p.7 — Scale/procedure: MTurk US, ≥97% approval, ≥1000 tasks; screening test; sentiment 566 (Beer) + 552 (Amzbook) workers, ~100/condition; LSAT 508, 35% pass screening, 100/condition; item time ~17 s (sentiment) vs ~1 min (LSAT); pay $15.77/h and $23.34/h.

## Results

- p.7 — Team(Conf) complementary on all tasks: Beer μ=0.89±σ=0.05 vs AI 0.84 and human 0.82±0.09; relative gains over unassisted: Amzbook +2.2%, LSAT +20.1%.
- p.7-8 — No significant difference: Top-1 vs Top-2 (p=.40/.42/.68 Beer/Amz/LSAT); any explanation vs Team(Conf) (p=.24/.22/.64); Adaptive vs Team(Conf) (p=.31/.28/.87); Adaptive-Expert vs Adaptive-AI (p=.19/.43). T-tests with Bonferroni.
- p.8 — Split by AI correctness (Fig 4B): Top-1 explanations better than confidence-only when AI correct, worse when AI incorrect (Beer, LSAT); consistent with psychology: explanations make listeners agree even when wrong.
- p.9 — Agreement (Fig 5): Adaptive reduces human–AI agreement on low-confidence items — participants "consider the AI more when it is confident and solve the task themselves otherwise", but effect insufficient to lift final accuracy.
- p.9-10 — Fig 6: potential for complementarity depends on error-distribution overlap; Amzbook had little "easy-for-human-but-AI-wrong" mass → smallest gains.
- p.10 — Fig 7: AI-assistance usefulness ratings higher for Adaptive-Expert than Conf (Beer 70% vs 57%; Amzbook 65% vs 49%; LSAT 63% vs 45%); explanation-usefulness lower than assistance-usefulness (Beer 53% expert vs 38% AI); perceived usefulness did not translate into performance — consistent with Bucinca et al.
- p.11-12 — Qualitative codebook (409 unique responses, mean Cohen κ=0.71): AI as Prior Guide 47%, AI as Post Check 25%, Mostly Ignore 22%, Mostly Follow 6%; 22% self-reported using confidence, of them 27% used an explicit personal confidence threshold (83±8 Beer, 89±7 Amzbook, 90±0 LSAT); 13% fall back to AI when personally unsure (truth-default behaviour).
- p.12 — LSAT: only 2% used explanations to validate the AI vs 17% in sentiment — "verifying AI's explanations is costlier" on hard tasks.

## Discussion / limitations

- p.12-13 — Authors' limitations: single metric (accuracy); crowd tasks may not generalize to expert/high-stakes domains; user expertise not explored (suggest within-subject design); only two presentation styles; subjective ratings post-hoc only.
- p.13 — Explanations increased "blind trust rather than appropriate reliance" (§6.2); maximally convincing explanations may be a poor design objective ("informative, instead of just convincing").
- p.13-14 — §6.3: comparable accuracy ≠ complementary partners (error independence matters); timing of AI recommendation matters — showing AI answer before human attempt "makes it almost impossible for the human to reason independently"; "there is a strong tension between the competing objectives of speed, accuracy, and independence" (p.14).
- p.14 — Conclusions: >1,500 participants; all teams complementary; no explanation condition beat confidence baseline; net improvement minimal.

## For this thesis (draft hooks)

- Null result anchors §2.3.1: explanations alone don't calibrate reliance — motivates verification-based intervention over information-based.
- Split-correctness result = quantified "explanations hurt exactly when AI is wrong" — the case for execution-based evidence.
- Personal confidence thresholds (users invent their own!) support using *human* confidence as gating signal, not only AI confidence.
- Verification cost on hard tasks (LSAT 2%) previews RQ2; speed–accuracy–independence tension is RQ2's framing, cite here.
- Their limitations = thesis opening: between-subject design, non-code tasks, AI (not LLM) confidence; thesis: within-subject, code tasks, human-confidence gate.
