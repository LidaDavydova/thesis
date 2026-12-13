# Schemmer2022 — A Meta-Analysis of the Utility of Explainable Artificial Intelligence in Human-AI Decision-Making

| Field | Value |
|-------|-------|
| Key | `Schemmer2022` |
| Authors | Maximilian Schemmer, Nicolas Hemmer, Michael Nitsche, Niklas Kühl, Michael Vössing (KIT) |
| Venue | AIES '22 (Oxford), ACM, DOI 10.1145/3514094.3534128, arXiv 2205.05126v2 |
| Rank | Q1/Q2 AI-ethics-specialized ACM conference (core ranking not re-checked) |
| Citations | 176 (OpenAlex, 2026-12-12) |
| Section | The interventions section, explanations subsection and the comparative-evaluation subsection |
| Tier | 1 — read in full |

## Contribution

First meta-analysis of XAI-assisted decision-making, isolating the marginal effect of explanations themselves from that of AI advice: pooled random-effects effects show explanations add nothing to task performance over the AI prediction alone, while AI advice (without explanations) helps modestly — with large between-study heterogeneity and prediction intervals crossing zero (pp. 1, 4-6, 8).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 4 | The pooled outcome is exactly the thesis's causal question — whether informational interventions move decision quality; explanation-vs-acceptance dissociation directly relevant (pp. 4, 8) |
| Verification-as-cost | 2 | Cost of verification not measured; only discussed conceptually (p.7 discussion of trust calibration) |
| Code/LLM context | 0 | Pre-LLM tabular/text classification studies (pp. 3-4 corpus description) |
| Experimental method | 4 | Random-effects meta-analysis, Hedges g, prediction intervals, subgroup tests; degraded by dispersion-reporting exclusions (pp. 3-4, 8) |
| Education relevance | 0 | None |

**10/20 — MEDIUM.** The quantitative backbone of the explanations-scepticism that motivates the confidence gate: the thesis does not hypothesize that more explanation improves decisions — a meta-analytic null licenses replacing information supply with conditional evidence supply. Serves the design rationale of RQ1 (why the adaptive arm adds execution, not explanation).

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Structured literature review + random-effects meta-analysis (Hedges g), prediction intervals, subgroup analyses (pp. 3-4) |
| Validation | SCOPUS search string, classification tasks with accuracy outcome, between-subject designs, effect-size computability filters; dispersion metrics extracted from plots where studies did not report them numerically (pp. 3-4, 8) |
| Subjects | 9 articles / 44 studies entering synthesis after screening from 393 records (pp. 3-4) |
| Metrics | SMD on task accuracy for AI-vs-XAI and human-vs-XAI contrasts; data-type subgrouping (pp. 4-6) |
| Evidence | Confidence and prediction intervals reported side by side; heterogeneity via I² (p. 4) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Explanations do not improve decisions | AI-vs-XAI pooled SMD 0.07, CI [-0.15, 0.30], n.s.; I²=57.00% over 999 observations; PI [-0.59, 0.74] (p. 4) |
| AI advice (no explanations) helps | Human-vs-XAI pooled SMD 0.59, CI [0.39, 0.79], over 5,083 participants; but I²=85.40% and PI -0.54 to 1.71 — the authors stress this is the effect of AI advice, not of explanations (p. 4) |
| Data-type subgroup split | Tabular: SMD 0.01, CI [-0.24, 0.26] n.s.; Text: SMD 0.72, CI [0.50, 0.93]; the subgroup difference is significant (Q-test p. 6; SMD values on p. 5); subgroup sample 31 studies / 4,702 participants (p. 4) |
| Study-level extremes | Best study-level explanation effect +1.36 (example-based, van der Waa); most negative -0.55 (Alufaisan, COMPAS anchor) — opposite signs within the same AI-vs-XAI contrast (Fig. 2, p. 5); the -0.45 for the same COMPAS task belongs to the human-vs-XAI contrast (Fig. 3) |
| Acceptance rises where accuracy does not | Several studies show explanations increasing acceptance of AI advice regardless of correctness — read as a risk of manipulation, not a success metric (p. 8) |
| Follow-the-AI asymmetry | Participants adopt correct AI advice more often than incorrect advice, and explanations do not change this pattern (p. 6) |
| Heterogeneity is the headline | Substantial I² throughout; single-study effects range from strongly positive to negative; the authors decline causal conclusions (pp. 4, 8) |

## Quotes

- "Therefore, future research should investigate design mechanisms that enable appropriate reliance." (p. 9)
- Explanations increasing acceptance "can be understood as a form of manipulating people to blindly accept AI advice" (p. 9)

## Limitations and threats

Authors' own (p. 8): online-laboratory samples dominate; heterogeneous algorithms and explanation types pooled; tabular subgroup rests on only 2 articles; dispersion statistics had to be recovered from plots in places; studies that omitted dispersions shrank the AI-vs-XAI contrast to 11 studies; no causal conclusions.

Not admitted by the authors: the corpus predates LLM conversational advice — recommendation-style AI delivering fluent, confident text is absent from the pooled studies, so the null covers structured-advice interfaces only; confidence displays were coded as "explanations" in some studies, which blurs the boundary between informing the user and persuading the user; and pooled accuracy ignores how much verification effort each condition imposed — a cost dimension a meta-analysis of published means cannot see. This is the opening: the thesis treats verification effort as a first-class outcome and delivers evidence (execution) rather than explanation, on precisely the gap this paper documents.

## Takeaway

Schemmer2022 is the citation that converts "explanations might not help" from an opinion into a measured field-level result: across the 11 studies that isolate explanations (999 observations) the marginal value of an explanation for decision accuracy is statistically indistinguishable from zero, while acceptance can rise without accuracy — the empirical licence for the thesis's design choice (an execution-based verification gate instead of richer explanation) and for rejecting acceptance as a primary outcome.

## Snowball

- Backward (verify before citing): paraonurusha automation-bias review; Bansal2021 (in bib); Buçinca2021 (in bib); van der Waa et al. 2021 example-based explanations; Alufaisan et al. 2021 COMPAS fairness study; Lai et al. 2021 fairness XAI; Zhang et al. 2020 visual explanations; Fügener et al. 2021 confidence-withhold studies.
- Forward: OpenAlex citing list not yet run.
