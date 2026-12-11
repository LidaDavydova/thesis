# Schemmer2023Appropriate — Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations

| Field | Value |
|-------|-------|
| Key | `Schemmer2023Appropriate` |
| Authors | Max Schemmer, Niklas Kühl, Carina Benz, Andrea Bartos, Gerhard Satzger |
| Venue | IUI '23 (28th Intl. Conf. Intelligent User Interfaces), 2023, 13 pp., version of record v1.1 |
| Rank | CORE A conference (ranking not re-checked) |
| Citations | 528 (OpenAlex, 2026-12-12) |
| Section | Trust, Reliance, Calibration (first use); Confidence-as-signal section (confidence mediation) |
| Tier | 1 — the measurement concept chapter 2's reliance vocabulary leans on |

## Contribution

Turns "appropriate reliance" from an intuition into a metric. Requires an initial human
decision before advice (judge-advisor style), excludes AI-confirms-human cases, and defines
the two-dimensional Appropriateness of Reliance: relative self-reliance against incorrect
advice and relative AI reliance against correct advice, each a ratio over the relevant
confusion-matrix cell (pp.4-5). Appropriate reliance is then defined against complementary
team performance: team beats the better of human and AI (p.5). Tests one intervention
(LIME-style feature importance) against advice-only in a controlled experiment (pp.7-9).

## Relevance

| Dimension | 0-5 | Reason |
|-----------|-----|--------|
| Construct match (appropriate reliance/calibration) | 5 | Defines and operationalises the thesis' central construct; its four reliance outcomes are exactly the thesis' decision cells once the trial flow is initial answer → recommendation → revised answer |
| Verification-as-cost paradigm | 2 | Cost never measured; but the required sequential protocol and its anchoring caveat bear directly on trial design (p.11) |
| Code/LLM context | 0 | Deceptive hotel-review classification with an SVM; no code, no LLM |
| Experimental method | 4 | Randomised between-subject experiment, validated scales, SEM with mediation (pp.7-10), though the task is near chance for humans (p.11) |
| Education relevance | 0 | Adult crowd workers, no educational setting |

**Relevance score: 11/20 — HIGH.** Serves the secondary reliance outcome and the
measurement design; its confidence-mediation result (p.9) directly informs the
confidence-as-signal section.

## Method and validation

| Field | Detail |
|-------|--------|
| Type | Randomised between-subject online experiment + structural equation model |
| Validation | Attention check, manipulation check, Cronbach 0.89 trust scale, SEM fit indices (pp.7-10) |
| Subjects | 200 Prolific participants (199 analysed; age mean 27.5) (pp.7-9) |
| Task | Deceptive vs genuine hotel review (400 + 400 pool), SVM advisor at 86% accuracy, advice down-sampled to half-correct; 16 reviews; advice with or without feature-importance explanations (p.7) |
| Measures | Relative AI reliance, relative self-reliance, change in self-confidence (7-point Likert before and after advice), trust, accuracy; incentive pay 5.83 Euro base plus 12 Cents per correct decision (pp.7-8) |
| Evidence | Advice + explanations raised relative AI reliance while self-reliance against wrong advice stayed unchanged; complementary team performance not reached; explanation effect on AI reliance partially mediated by the change in self-confidence (p.9) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Advice-only groups self-rely strongly but take little correct advice | self-reliance against wrong advice 71.87%, AI reliance on correct advice 29.59% (p.9) |
| Explanations increase uptake of correct advice without a significant drop of self-reliance | AI reliance 38.87%, self-reliance 69.45% (p.9) |
| Effect of explanations on AI reliance partially mediated by change in self-confidence | mediation confirmed in the SEM; direct confidence path to self-reliance absent (p.9) |
| Explanations did not shift trust; trust shifted both reliance directions | trust to self-reliance negative, trust to AI reliance positive, both at the strictest significance level reported (p.10) |
| Complementary team performance not achieved | team not significantly above the better individual, so appropriate reliance in their own sense was NOT displayed (p.9) |

## Quotes

- "Reliance itself is defined as a behavior [18, 45]. This means it is neither a feeling nor an attitude but the actual action conducted." (p.3)
- "This means explanations of AI decisions can reduce the share of under-reliance." (p.9)
- "the claim that explanations would reduce overreliance [6, 9] does not seem to hold for all kinds of tasks" (p.10)
- "It further suggests that new techniques must be developed to distinguish incorrect AI advice." (p.10)

## Limitations and threats

Authors' own (p.11): deception detection is near-chance for humans, so discrimination and
hence complementary performance were nearly out of reach; only one explanation technique;
classification only; the alone-first sequential protocol may anchor and could itself have
caused the low uptake of correct advice.

Not admitted by the authors: the near-chance task also means a large part of "correct
self-reliance" is luck, so the reassuring "self-reliance unchanged" result rests on a task
where humans have little signal to defend; advice correctness was fixed by sampling rather
than experienced frequencies; the metric has no notion of how much effort the decision
cost — appropriateness is scored on outcomes alone. This is the opening: a thesis metric
that prices verification effort and uses execution evidence instead of asking humans to
discriminate on opaque text features.

## Takeaway

Supplies the operational definitions the thesis needs for any appropriate-reliance claim,
and two load-bearing results: confidence is the channel through which supportive
information increases advice uptake (so a support that lifts confidence can manufacture
reliance rather than insight), and outcome-only metrics ignore the cost of deciding — both
quoted-warrant material for a confidence-gated, execution-verified policy.

## Snowball

Backward (all already cited or verifiable classics): LeeSee2004, Bansal2021, Bucinca2021,
Wang & Yin 2021 (IJJ — NOT in bib, verify before citing), PoursabziSangdeh2021,
Yang et al. 2020, Talone 2019 (thesis, gray literature), Lai et al. 2021 survey
(NOT in bib — candidate for the survey gap in topic.md).
Forward: OpenAlex citing list not yet pulled.
