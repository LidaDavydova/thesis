# CFFPartialInfo

| Field | Value |
|---|---|
| Key | `CFFPartialInfo` |
| Authors | Sander de Jong, Ville Paananen, Benjamin Tag, Niels van Berkel |
| Venue | PACM HCI 9, 2, Article CSCW048 (CrossRef, published 2025-05-02; CSCW 2025) |
| Rank | CORE A* venue (CSCW/PACM HCI) |
| Citations | 84 (OpenAlex, 2026-12-23) |
| Section | 2.3 |
| Tier | 1 — read in full |

## Contribution

Two online between-subject studies (N=264 graph shortest-path, N=210 spelling/grammar
correction) testing **partial explanations** — the AI suggestion is accompanied by only a
part of the solution evidence (one random edge, or start+end edges; a missing word) — as a
**cognitive forcing** intervention. Explanations raise both performance and reliance;
full explanations raise reliance most. Partial explanations cut reliance on *incorrect*
suggestions (less overreliance than full) but pay for it with underreliance on *correct*
ones, so full still wins on accuracy. Task difficulty interacts throughout: medium tasks
are performed *worse* than hard ones in both studies. This is the direct design
precedent for withholding part of the evidence to force checking — the mechanism the
thesis' evidence panel contemplates.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Over-/underreliance on AI suggestions is the measured core construct, per suggestion (pp. 10-13, 19-20) |
| Verification-as-cost | 5 | Operationalises "raise the cost of accepting an explanation" by withholding part of it; intro frames reliance as Vasconcelos-style cost–benefit weighing of explanation difficulty against benefits (p. 2) |
| Code/LLM context | 2 | Simulated classic-AL algorithms and spell-checkers; no code, no LLM; spelling tasks are the closest analog to text work (pp. 7-8, 16-17) |
| Experimental method | 5 | Two studies, N=264/210, binomial GLMMs with reported VIF, Tukey post-hocs, within-subject difficulty manipulation (pp. 9-10, 19) |
| Education relevance | 2 | Layperson Prolific samples; the student-sample critique and simulation-training suggestion are meta-level, not learner data (pp. 24-25) |

**19/20 — HIGH.** RQ link: strongest experimental evidence for §2.3 that *how much* of the
explanation is shown changes reliance, and the only one that measures the trade-off both
ways (less overreliance **and** more underreliance) — exactly the risk profile of showing
students partial evidence and asking them to verify the rest.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Study I | Shortest path in weighted graphs (6/10/14 nodes = easy/medium/hard), 12 tasks, 4 between-subject explanation styles: baseline, single edge, ends, full (pp. 7-8) |
| Study II | Correct spelling/grammar errors in text segments (TOEFL preparation texts), baseline / partial (a word missing) / full, + reading proficiency as covariate (pp. 15-16) |
| AI simulation | Suggestions from a known algorithm; 9 correct + 3 incorrect = 75% accuracy, accuracy value not communicated, participants told the AI is imperfect (p. 8) |
| Participants | Study I N=264 (from 280, attention check), Mage 36.84 SD 12.50, Prolific; Study II N=210 (p. 9, abstract p. 1) |
| Analysis | Binomial GLMMs (glmer/lme4), VIF 1.00-1.51, performance model explains 45% of variance, Tukey-corrected post-hocs (pp. 9-10) |
| Individual traits | NFC (18 items), subjective numeracy (Study I), reading proficiency (Study II) (pp. 7-8, 16) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Explanations lift performance over baseline (Study I) | Ends p=0.016, Full p<.001; Single Edge only a tendency p=0.053 (post hoc) | 10 |
| Performance GLM estimates vs baseline | Single Edge +0.63 p=0.011, Ends +0.73 p=0.003, Full +1.23 p<.001; reliance +1.71, correctness +1.23 | 10 |
| Partial ≈ Full on performance (Study I) | Ends–Full p=0.192, Single–Full p=0.086 (not significant) | 10 |
| Explanations raise reliance (Study I) | baseline 44% SD 19 → 60% SD 19 across explanation styles | 9 |
| The core trade-off | reliance on BOTH correct and incorrect suggestions significantly lower for partial than full (all p<.001) → less overreliance but more underreliance (§3.2.9) | 13 |
| Medium worse than hard (Study I) | Medium–Hard −0.37 p=0.005 performance | 10 |
| Medium worse than hard (Study II) | Medium–Hard −0.68 p<.001 performance | 18 |
| Explanations lift performance (Study II) | partial +0.38 p=0.013, full +0.87 p<.001 vs baseline (post hoc) | 18 |
| Explanations lift reliance (Study II) | partial +0.59 p<.001, full +1.50 p<.001; Full–Partial 0.91 p<.001 | 19 |
| Study II does NOT replicate the difficulty/correctness reliance pattern | reliance: no difficulty effect, no correct-vs-incorrect difference (all ns) (§4.2.8) | 19-20 |
| NFC helps selectively | Study I: high NFC → better performance, negative correlation with overreliance; Study II: NFC r=0.14 p=0.042 with reliance on correct only | 24, 19 |
| Users prefer the full picture (Study II) | satisfaction full 4.15 / partial 3.95 / baseline 3.57; trust full 3.31 / partial 2.78 / baseline 2.43 | 20-21 |

## Quotes

> "This means that partial explanations result in significantly less overreliance than
> full explanations but also introduce underreliance on correct AI suggestions." (p. 13)

> "Our results show that partial explanations reduce overreliance on AI suggestions
> compared to full explanations and reduce users' reliance across the board." (p. 22)

> "In contrast to our results, they found that more salient explanations reduce
> overreliance on AI suggestions." (p. 23)

> "While partial explanations reduced overreliance on incorrect AI suggestions, they also
> reduced reliance on correct AI suggestions, which negatively impacted participants'
> overall accuracy." (p. 25)

## Limitations

Authors' own (p. 25): two proxy tasks among laypersons, no time pressure, non-critical
domains; NFC does not capture AI experience; Buçinca proxy-task caution acknowledged;
single-moment interaction, no trust development over time — longitudinal work needed.
Not admitted, opening for the thesis: the headline overreliance reduction rests on Study I
§3.2.9 only — in Study II the correct-vs-incorrect reliance difference is **not**
significant (§4.2.8), so "partial explanations reduce overreliance" is study-specific, not
replicated within the same paper; no comprehension/verification-time measure despite the
cost argument; the 75%-accuracy, 3-incorrect-suggestions design makes the base rate of
overreliance events small; the medium<hard anomaly is hypothesised-about but not measured.

## Takeaway

For §2.3: withholding part of an explanation is a working cognitive-forcing lever — it
cuts overreliance — but it is **indiscriminate**: it cuts correct-suggestion acceptance
too, and users like it less. Any thesis design that shows students *partial* evidence must
therefore claim the benefit explicitly (fewer accepted errors) rather than accuracy, and
should pair withholding with a prompt to verify, since the paper's own framing is
cost-based: raise the cost of blind acceptance, not of engagement. The
Study-I-only/Study-II-null asymmetry is a caution for citing this paper: quote §3.2.9 for
the overreliance effect and disclose §4.2.8. The medium<hard anomaly supports the thesis
move of stratifying by task difficulty rather than pooling.

## Snowball

Backward: Bunt et al. 2012 IUI «Are explanations always important?» (cost of explanations,
HIGH for the §2.3 cost framing); Vasconcelos et al. 2023 CSCW (already flagged — direct
contrast, salience reduces overreliance); Lai et al. 2023 CSCW selective explanations;
Salimzadeh, He, Gadiraju 2023 UMAP «A Missing Piece in the Puzzle: task complexity in
human-AI decision making» (HIGH for the difficulty-stratification argument); Danry et al.
2023 CHI question-framed explanations; Buçinca et al. 2021 cognitive forcing (already in
repo). Forward: 84 OpenAlex citations to triage later.
