# Zhang2024Verify — You Can Only Verify When You Know the Answer

| Field | Value |
|-------|-------|
| Key | `Zhang2024Verify` |
| Authors | Zhang, Zelun Tony; Buchner, Felicitas; Liu, Yuanting; Butz, Andreas (LMU Munich / fortiss) |
| Venue | MuC '24 (Mensch und Computer, Karlsruhe), pp. 156-170, DOI 10.1145/3670653.3670660 |
| Rank | Q3/Q4 German HCI conference (not re-checked) |
| Citations | 20 (OpenAlex, 2026-12-12) |
| Section | The interventions section (explanations subsection) and the comparative-evaluation subsection |
| Tier | 1 — read in full |

## Contribution

Identifies *decision difficulty* as the moderator that sorts the contradictory XAI overreliance literature: in a controlled experiment (N = 200, instances pre-selected to span difficulties) feature-based explanations reduce overreliance only on easy decisions, vanish as difficulty grows, and may reverse on the hardest items (pp. 1-2, 5-7).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 5 | Overreliance × difficulty × verifiability is the exact moderating structure the thesis gate exploits (pp. 1, 5) |
| Verification-as-cost | 4 | Causal reading via Fok & Weld: explanations work only where verification is already possible — verifiability, not information, is the mechanism (p. 8) |
| Code/LLM context | 0 | Logistic regression on biographies, LIME highlights (p. 3) |
| Experimental method | 4 | N = 200, mixed-effects models, pre-study instance selection with behavioral difficulty scores; one task family caps it (pp. 3-5) |
| Education relevance | 0 | None |

**13/20 — HIGH.** The difficulty-interaction anchor: with this paper in hand the chapter can state precisely why more explanation cannot rescue hard items — verification needs a reference the user already has — which is the exact hole an execution-based check fills, since running code supplies the reference the user lacks. Also the methodological precedent for behavioral (not self-report) difficulty measurement.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Between-subject online experiment (explanations vs none) on profession classification from biographies, LIME text highlights, Prolific (pp. 3-4) |
| Validation | Pre-study with 12 volunteers to pre-select 30 wrong-AI instances, dropping 11 where labelers matched the AI, then selecting 14 of the remaining 19 spanning difficulties; experienced AI accuracy fixed at 73.7%; no feedback (p. 4) |
| Subjects | 237 completed; 34 attention-check and 3 speed exclusions; N = 200: 97 with explanations, 103 without (p. 5) |
| Metrics | Agreement with wrong AI and accuracy on wrong-AI items; mixed-effects logistic regressions with participant controls; subjective consideration items (exit survey, 91 of 200 answered) (pp. 4-6) |
| Evidence | Main effects + interaction on agreement; accuracy interaction not significant; cluster analysis easy/medium/hard (pp. 5-6) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Explanations help only easy decisions | Agreement with wrong AI lower with explanations at the easy end, higher at the hard end; interaction significant (p. 5) |
| Overall explanations increase overreliance | Significant main effect toward agreement — supply of plausible inner workings is itself persuasive (p. 5) |
| Any AI advice hurts at every difficulty | Both explanation conditions below no-AI accuracy at all difficulties; AI recs induced overreliance even on the easiest items (pp. 6-7) |
| Accuracy mirror | Explanations raised accuracy on easy items only; interaction trend not significant; hard items identical with or without explanations (p. 6) |
| The process is unconscious | Subjective consideration of the AI unaffected by difficulty or explanation while behavior moved systematically (pp. 6-7) |
| Difficulty measured behaviorally | Inter-participant agreement (0 = everyone agrees, 1 = guessing); self-rated difficulty rejected because ratings drift within a session (pp. 3-4) |

## Quotes

- "You Can Only Verify When You Know the Answer" (title, p. 1 — the paper's own summary of the mechanism)
- "All of this appears to happen unconsciously" (p. 7)
- "other approaches than explaining the mechanisms behind AI recommendations may be necessary" (p. 8)

## Limitations and threats

Authors' own (pp. 7-8): one task family (biographies, five professions); hardest available instances still short of maximal difficulty — final difficulty scores topped out at 0.66 (p. 5), so the reversal on very hard items is a trend consistent with prior work rather than a directly observed strong effect; explanations were generic LIME highlights, plausibility not faithfulness.

Not admitted by the authors: their difficulty construct is about ambiguity between plausible options at constant effort, so the study cannot separate "cannot verify" from "verification would take more inferential work" — for the thesis the distinction matters because execution evidence changes the *cost* side exactly where Zhang's explanations change the *capability* side; and no policy design was tested: the paper diagnoses the moderation but offers no gate, leaving open when and for which items any support should appear. This is the opening: the thesis operationalizes the diagnosis — escalate to independently obtainable evidence precisely on the items where the user lacks a reference.

## Takeaway

Zhang2024Verify lets the thesis state the explanation literature's conditional structure in one sentence and thereby derive the intervention: explanations presuppose verification ability, so they fail on exactly the confident-but-mistaken items the trial targets; execution-based verification supplies what the user cannot — a reference independent of their own knowledge — which is why the adaptive arm is expected to bite hardest on hard items, where explanations and forcing both plateau.

## Snowball

- Backward (verify before citing): Fok & Weld verifiability theory (arXiv 2305.07722, 2023) — key candidate for the bib; Papenmeier et al. CHI 2022 mistake perception; Lu & Yin CHI 2021 reliance heuristics; Wang & Yin IUI 2021 comparative explanations (already a readings.md candidate); De-Arteaga BIOS dataset paper; Liu/Lai/Tan OOD-explanations study.
- Forward: OpenAlex citing list not yet run (low count, 20).
