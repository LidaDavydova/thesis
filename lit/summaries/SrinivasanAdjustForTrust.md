# SrinivasanAdjustForTrust — Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

| Field | Value |
|-------|-------|
| Key | `SrinivasanAdjustForTrust` |
| Authors | Srinivasan, Tejas and Thomason, Jesse (per references.bib) |
| Venue | IUI '26, Paphos, DOI 10.1145/3742413.3789136, arXiv 2502.13321v2 |
| Rank | Q1/Q2 flagship interaction systems conference (core ranking, not re-checked) |
| Citations | 22 (OpenAlex, 2026-12-12) |
| Section | The interventions section, adaptive and selective subsection |
| Tier | 1 — read in full |

## Contribution

Trust-adaptive intervention policy: reveal supportive explanations only when the user's just-reported trust is low and counter-explanations (reasons the AI may be wrong) only when it is high — cutting total inappropriate reliance by up to 38% and raising decision accuracy by up to 20% (p. 1); the same gating logic transfers to an LLaMA-3.1-8B assistant choosing which chain-of-thought rationale to display (p. 11).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 4 | Over-/under-reliance as the target outcome, dynamic self-report as the gate signal, asymmetric thresholds — the thesis construct with trust instead of confidence in one's own answer (pp. 2, 6-8) |
| Verification-as-cost | 4 | Interventions priced in forced-read delays and selective revelation; asymmetric-cost discussion ("is all inappropriate reliance equally bad") is exactly the thesis's trade-off framing (pp. 6, 12) |
| Code/LLM context | 2 | An LLM assistant study with self-consistency confidence (p. 10), but science-QA and diagnosis tasks, not programming |
| Experimental method | 3 | Human study is between-subject with 20-30 users per cell and interaction-level aggregation — direction clear, precision low (pp. 4, 12) |
| Education relevance | 0 | Prolific adults and physicians; no students |

**13/20 — HIGH.** The closest existing implementation of the thesis's architecture: a per-trial, threshold-gated policy on a dynamic self-report that switches what the system reveals. It validates the gating design pattern while marking the thesis's difference — the signal (confidence in own answer, not trust in the AI) and the payload (execution evidence, not more text) — and its physician data show experts are not immune to trust-induced reliance errors.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Between-subjects randomized human studies (simulated AI) + LLM-assistant study (pp. 3-4, 10) |
| Validation | Calibrated vs overconfident AI at 71% and 64% accuracy (p. 5). Trust-report and AI-experience confound checks null (pp. 16-17); clustered bootstrap significance |
| Subjects | Prolific adults (30 per ARC condition), professional medical doctors (20 per Diagnosis condition) (p. 4) |
| Metrics | Disagreement-trial Switch Rate, Over-Reliance, Under-Reliance, Total Inappropriate Reliance, Final Decision Accuracy (p. 5) |
| Evidence | Intervention effects reported per trust regime (low/high trust interactions), not per arm — the analysis is already stratified by the gating variable (pp. 6-9) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Trust extremes bias reliance in opposite directions | Correlations of trust with switch/over/under-reliance strong and significant across settings — cited in words, digits obfuscated (pp. 5-6) |
| Low-trust support works when gated | Supporting explanations shown at trust ≤4 cut under-reliance, total inappropriate reliance and lifted accuracy on low-trust interactions (p. 7) |
| Always-on explanations backfire | Showing them at all trust levels worsened Diagnosis accuracy and raised under-reliance in one setting (p. 7) |
| High-trust counter-explanations work | Gated at trust above 8, they cut over-reliance and raised accuracy significantly (p. 8) |
| Combined policy is best | Support-low + counter-high outperformed either alone in both human settings (p. 9) |
| Friction nuance | A fake "AI is thinking" delay did nothing; a forced pause before deciding at high trust helped (p. 9) |
| LLM transfer | Self-consistency confidence + rationale gating moved accuracy from 58.4% to 67.8% and cut over-reliance from 65.1% to 44.4% in the LLaMA-3.1-8B study (p. 11) |
| Trust is hard to infer | Surface interaction features detect high/low trust only weakly (very low F1 ≤ 0.5, at best moderate correlation — the paper's words) — self-report remains necessary (p. 11) |

## Quotes

- "extreme values of user trust act as a cognitive bias for users in subsequent human-AI interactions, resulting in higher inappropriate reliance" (p. 6)
- "Is all inappropriate reliance equally bad?" (p. 12)

## Limitations and threats

Authors' own (p. 12): mostly simulated AI for accuracy control; Prolific participants' motivation misalignment; US/UK only; small cells due to recruitment cost, between-subjects only; trust reports assume feedback of ground truth every trial.

Not admitted: the study measures reliance choices but never measures the cost of the interventions in time or effort at trial level, and the revealed payloads are rationales — text the user can only read, never run; the ground-truth-feedback assumption is load-bearing and silently supplies for free exactly what the thesis makes participants pay attention for. This is the opening: the thesis keeps the gating pattern but swaps the payload for executable evidence and puts verification effort on the measurement axis.

## Takeaway

Adaptive revelation gated on a per-trial self-report is proven architecture for cutting inappropriate reliance in both directions — with trust as signal and explanations as payload. The thesis inherits the architecture and changes both variables: confidence in one's own answer as the gate, execution-based evidence as the payload, trial-level effort as the measured cost.

## Snowball

- Backward (verify before citing): Lee & See 2004 [41]; Buçinca et al. 2021 [6]; Bansal et al. 2021 [3]; Schemmer et al. IUI 2023 [50]; Ma et al. CHI 2024 self-confidence calibration [45] — NOT in bib, distinct from bib Ma2024, candidate for readings.md; Swaroop et al. IUI 2025 overreliance-rate personalization [64]; Bhatt et al. AAAI 2025 personalized policies [5]; Si et al. NAACL 2024 [61]; Kim et al. FAccT 2024 uncertainty expression [37]; Wang & Yin 2021 [66].
- Forward: OpenAlex citing list not yet run (2026 paper, few links).
