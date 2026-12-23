# ApproRelianceReview

| Field | Value |
|---|---|
| Key | `ApproRelianceReview` |
| Authors | Muhammad Raees, Vassilis-Javed Khan, Ioanna Lykourentzou, Konstantinos Papangelis |
| Venue | CHI 2026 (CrossRef, published 2026-04-13, Barcelona) |
| Rank | CORE A* conference (CHI) |
| Citations | 37 (OpenAlex, 2026-12-23) |
| Section | 2.2 |
| Tier | 1 — read in full |

## Contribution

Analytical review of **56 empirical studies** (Jan 2018 – May 2025, PRISMA + snowballing,
inter-rater κ=0.80, corpus on OSF) of how human-AI decision-making research *measures*
appropriate reliance and *what interventions* achieve it. Central audit finding: the field
dominantly reports accuracy, agreement and switch fractions — **none of which captures
appropriateness** — over a design scene skewed to crowd-worker novices on low-stakes toy
tasks with paid-but-hurried protocols. Intervention map (Table 4): cognitive forcing,
deductive/natural-language XAI and second opinions help; task difficulty, poor
self-assessment and feature-based XAI hurt; example-based XAI and uncertainty displays do
nothing. The authors coin **«slow human-AI interaction»** and recommend reflective,
**layered disclosure** — show high-level information first, let the user drill down into
evidence — which is precisely the evidence-panel design the thesis proposes.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Appropriate reliance/over-reliance IS the reviewed construct; definitional synthesis (traditional, appropriateness, dominance views, pp. 4-6) and an intervention-impact map (p. 13) |
| Verification-as-cost | 4 | Explains reliance through benefit-vs-cognitive-cost weighing (Vasconcelos, cognitive-effort discounting, p. 13) and prescribes raising verification engagement at controlled cost (layered disclosure, p. 16); synthesises rather than measures verification effort |
| Code/LLM context | 2 | One LLM-uncertainty study in corpus (Kim et al. FAccT'24), one BERT assistant; everything else classic ML on tabular/image tasks (pp. 23, Table 7) |
| Experimental method | 4 | Systematic PRISMA 2020 review, 534 screened → 56, κ=0.80, full coding tables published on OSF — but a review, not an experiment (pp. 3-4, 22-24) |
| Education relevance | 3 | Education is a named domain with 10 in-corpus tasks (grad admissions, LSAT, spell-checking, analytical reasoning, pp. 22); literacy/calibration recommendation targets learners' skills (p. 16) |

**18/20 — HIGH.** RQ link: the authoritative map for §2.2 — it fixes the vocabulary the
thesis needs (over-/under-reliance, RSR/RAIR) and documents that typical systems and
metrics favour *alignment* with the AI over *contest*, making verification-oriented
interventions (our evidence panel, our self-assessment prompts) the reviewed remedy
explicitly named in §6.2.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Protocol | PRISMA 2020 + snowballing; SCOPUS + ACM DL; 534 records → 73 full-text → 41 included + 15 snowballed = 56 studies (pp. 2, 19) |
| Coding | 3 coders, κ=0.80 agreement after discussion (p. 4); coding instruments on OSF |
| Corpus window | Jan 2018 – May 2025; PACM HCI 30%, IUI 25%, CHI 23% of papers (p. 4) |
| What was coded | definitions, metrics, protocols, domains, tasks, interventions + reported impact (pp. 4-5, Tables 1-8) |
| Corpus bias audit | 48/56 novice participants, 40/56 crowd workers, 2 studies with AI experts; mean payment $10.99/h (SD 4.24) negatively correlated with task volume (pp. 11-12) |
| In-corpus LLM-era studies | Kim et al. 2024 FAccT (LLM verbal uncertainty); He et al. 2024 HT (BERT assistant debugging) (p. 24, Table 8) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Corpus | 56 studies: 534 records screened → 73 full-text → 41 + 15 snowballed | 19 |
| Dominant metrics miss appropriateness | decision accuracy 35 studies, agreement fraction 21, switch fraction 15 — «Neither metric, however, captures whether the reliance was appropriate» | 9 |
| Appropriateness-native metrics are rare | RSR 9 studies, RAIR 10; over-reliance 12, under-reliance 10 as separate measures; WOA 4 | 9 |
| Subjective proxies dominate | confidence 20, trust Likert 18, usefulness 16, understanding 14; «do not necessarily reveal» appropriate reliance | 10 |
| Protocol split | concurrent single-step 20 vs sequential/multi-step 40; reliance-over-time under-studied | 10 |
| Novice problem | 48/56 lay users, 40 crowd workers (mean N 343.35 vs 35.33 non-crowd); 52% (29) use tasks irrelevant to users' expertise | 11 |
| Low ecological fidelity | 33% (19) studies simulate the AI / Wizard-of-Oz; payment $10.99/h SD 4.24, negatively correlated with workload → rushed workers | 11-12 |
| Interventions that increase over-reliance | feature-based XAI, high task difficulty, poor self-assessment, negative first impression | 13 |
| Interventions with no effect | example-based XAI, showing AI uncertainty | 13 |
| Interventions that reduce over-reliance | cognitive forcing, deductive/natural-language XAI, second opinions, partial explanations, cognitive cost | 13 |
| Explanations and over-reliance | «Many studies [5, 10, 102, 156, 157, 170] report that explanations increase users' over-reliance on AI advice» | 13 |
| Design direction critique | typical systems favour alignment with advice; burden of counter-evidence falls on the user; «systems that provide full-fledged answers might induce over-dependence» | 14 |
| White-box paradox | suppressing uncertainty «increase[s] automation bias, since users assume that XAI provides them with complete system understanding when in reality it does not» | 16 |
| Prescription | reflective **layered disclosure**: «showing only the high-level information first and letting the user drill down for detailed evidence» + «slow human-AI interaction» | 15-16 |
| Open gaps | no unified definition/metric for appropriate reliance; task–expertise mismatch; time-varying reliance; education domain under-used | 15, 17 |

## Quotes

> "Neither metric, however, captures whether the reliance was appropriate, i.e., the
> correctness of user decisions." (p. 9)

> "Many studies [5, 10, 102, 156, 157, 170] report that explanations increase users'
> over-reliance on AI advice." (p. 13)

> "systems that provide full-fledged answers might induce over-dependence" (p. 14)

> "a situation where explanations increase automation bias, since users assume that XAI
> provides them with complete system understanding when in reality it does not" (p. 16)

> "showing only the high-level information first and letting the user drill down for
> detailed evidence" (p. 16)

## Limitations

Authors' own (pp. 16-17): only SCOPUS + ACM (no IEEE Xplore), possible missed studies;
the Schemmer-anchored appropriateness definition is one of several categorisations —
dominance/traditional studies were coded through it; screening-dependent bias; corpus
stops at May 2025 (LLM-era studies barely represented — Table 7 shows almost no
LLM-assistant work). Not admitted, opening for the thesis: intervention «impact» is coded
from each paper's own reported significance, not re-analysed — meta-narrative, not meta-
analysis (no pooled effect sizes); the review's own education-domain evidence is left
unaggregated despite 10 education tasks.

## Takeaway

For §2.2 this is the citable audit that *how the field measures reliance* is broken:
accuracy/agreement metrics conflate alignment with appropriateness, so a thesis that
measures self-assessment-then-verify is positioned as measuring what the 35 accuracy-only
studies cannot. Its intervention map supplies the §2.3/§2.6 warrants: cognitive forcing and
*partial* evidence reduce over-reliance (our evidence panel = its «layered disclosure»
instantiation, quote p. 16); uncertainty displays and example-based XAI do not, which
argues against naive «show confidence» fixes; the white-box paradox warns that adding an
evidence panel can *inflate* felt understanding unless limitations are stated — design
mandate for the recommendation card. Its novelty critique (novices on toy tasks, paid to
rush) is also the boilerplate the thesis methodology chapter must explicitly answer with
student-participant realism.

## Snowball

Backward: Schemmer et al. 2023 IUI «Appropriate Reliance on AI Advice: Conceptualization
and the Effect of Explanations» (the definition anchor — fetch); Kim et al. 2024 FAccT
«I'm Not Sure, But...» (LLM verbal uncertainty → HIGH for §2.4); Cabitza et al. 2023 CHI
«AI Shall Have No Dominion» (dominance view + white-box paradox); Eckhardt et al. 2025
ACM Comput. Surv. reliance survey (sibling review); Springer & Whittaker 2019 IUI
progressive disclosure (layered-disclosure origin); Schoeffer et al. 2025 JAIR
«AI reliance and decision quality» (fresh theory+effects synthesis); Ma et al. 2025 CHI
deliberative AI. Forward: 37 OpenAlex citations to triage later.
