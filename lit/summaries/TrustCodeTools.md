# TrustCodeTools

| Field | Value |
|---|---|
| Key | `TrustCodeTools` |
| Authors | Ruotong Wang, Ruijia Cheng, Denae Ford, Thomas Zimmermann |
| Venue | FAccT 2024 (Rio de Janeiro), pp. 1475–1493 |
| Rank | CORE A conference (FAccT) |
| Citations | CrossRef 99; OpenAlex 201 (2026-12-23) |
| Section | 2.6, 2.7 |
| Tier | 1 — read in full |

## Contribution

A two-stage qualitative study of how software developers judge the trustworthiness of
AI code generation tools (Copilot/Tabnine). Study 1 (retrospective critical-incident
interviews, 17 professional developers) shows developer trust rests on perceived
**ability, benevolence and integrity** (Mayer's factors), is **situational** (stakes,
task complexity), and is badly calibrated because the tools provide no **trust
affordances** — developers fall back on intuition from private experience, with a stark
negativity asymmetry ("three good recommendations to build trust versus one bad
recommendation to lose trust") and a verification process they describe as draining and
productivity-destroying. Study 2 (design-probe sessions, 12 developers) evaluates three
concept groups — usage-statistics dashboards, multi-level quality/confidence indicators,
and control mechanisms — finding they scaffold trust judgments but introduce their own
interpretation burden and new biases. The design prescription most relevant to the
thesis: replace bare numeric confidence with explanations of *why* a suggestion is
flagged, to "encourage critical reasoning".

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 4 | Trust calibration (over-/under-trusting) is the framing construct; reliance behaviour itself is not measured — the paper studies attitudes and interface evaluation (pp. 2-3, 13) |
| Verification-as-cost | 4 | First-hand qualitative evidence that verifying AI code is expensive — half an hour for one bracket, "mentally draining", tool abandonment when verification slows the user (pp. 6-7) — and that quality indicators work by *steering* verification effort (pp. 12) ; no behavioural measurement though |
| Code/LLM context | 5 | The whole paper is AI-powered code generation (Copilot, Tabnine) in professional software engineering (pp. 3-4) |
| Experimental method | 3 | Rigorous qualitative work (critical-incident sampling, inductive/deductive thematic analysis, 39-code codebook) but interviews + design probes, N=17+12, single-company core, no inter-rater statistic, and the authors themselves call for controlled experiments (pp. 5, 15) |
| Education relevance | 2 | No educational setting, but benevolence findings capture skill-atrophy anxiety ("programming muscles", "robbing me from the opportunity to actually use my brain") and a demand for a learning-oriented "sensei" assistant (pp. 6-7) |

**18/20 — HIGH.** RQ link: the anchor citation for §2.6 (what trust in code assistants is,
what it rests on, why it mis-calibrates) and for §2.7 (its learner-relevant anxieties);
its trust-affordance design space supplies the §2.3 warrant for an evidence panel that
*explains what to check* rather than printing a confidence number.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Study 1 design | Critical-incident sampling + 60-min retrospective interviews; participants logged significant moments for a week beforehand (p. 5) |
| Study 1 participants | 17 developers (15M/2F, programming 2–25 yrs), one large technology company; all Copilot users (9 daily) (p. 5) |
| Analysis | Inductive thematic analysis; first author codebook, team refinement, final 39 codes (p. 5) |
| Study 2 design | Design probe study: animated low-fidelity concepts in PowerPoint, feedback on three concept groups (pp. 8, 11) |
| Study 2 participants | 12 developers (9M/3F, 4–45 yrs), sampled inside and outside the company; disjoint from Study 1 (p. 11) |
| Data window | Interviews Jul–Aug 2022; Copilot feature set described as of Jul 2020 (pp. 5, 15) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Trust basis | perceived practical benefits (ability), goal alignment (benevolence), trustworthy process (integrity), all mediated by stakes and task complexity | 5-6 |
| Ability judged by ease of building on outputs | developers accept non-compiling suggestions when fixing them is cheap; trust erodes when verification costs time (P13) | 6 |
| Benevolence includes long-term learning | fear of skill atrophy; demand for an assistant that "invests in you" | 6-7 |
| Situational trust | in high-stakes codebases AI gets only a "suggestive" role; mundane tasks yes, open-ended no | 6 |
| Intuition-only calibration | developers estimate ability from private experience: "once you've seen it 10 times..." | 7 |
| Negativity asymmetry | three good recommendations to build trust vs one bad to lose it | 7 |
| Verification is expensive | half an hour to find one extra bracket; review switching "mentally draining", "creates more work" | 7 |
| No intention channel | goals/preferences cannot be signalled except through code itself | 7 |
| Dashboard concept | usage stats vs model confidence as "reality check"; wants actionable tips; surveillance concerns | 8-9, 11-12 |
| Quality indicators steer verification | token-level low-confidence highlights tell developers where to look; file-level familiarity calibrates expectations | 12 |
| Confidence-number risks | hard to interpret, can induce uncritical acceptance or rejection of valid solutions | 12 |
| Control builds trust | respecting user-set boundaries is "the core of building trust"; controls double as interactive documentation of AI capacity | 12-13 |
| Control has cost too | context slider utility drops when managing it takes more time than it saves | 13 |
| Design prescription | explain *why* parts were flagged low-confidence instead of bare scores, to encourage critical reasoning | 14 |

## Quotes

> "If Copilot ever slows down... I would consider not using Copilot anymore." (p. 6)

> "It started as a co-pilot, but now it's the pilot and I'm becoming the co-pilot." (p. 6)

> "it takes three good recommendations to build trust versus one bad recommendation to
> lose trust." (p. 7)

> "low familiarity can be a sign of vulnerability for the machine. If I know [the AI tool]
> is not good at it. I will be more vigilant, careful when I'm writing the code myself or
> incorporating it... [the transparency signals] help me know how much I should be relying
> on it." (p. 12)

> "target where I'm reviewing the logic and say, yeah, it wasn't super confident about
> these parts, so I should look more closely at what it did there." (p. 12)

> "the ability to set a boundary [for Copilot] and have it respect that boundary is the
> core of building trust." (p. 12)

> "rather than solely relying on numerical confidence scores, which can be misleading or
> hard to interpret, AI tools could explain why certain parts of the code were flagged as
> low confidence to encourage critical reasoning." (p. 14)

## Limitations

Authors' own (p. 15): qualitative only — effects of interface designs on trust must still
be quantified in controlled experiments; samples strongly male-skewed; Study 1 drawn from
a single company; data collected mid-2022 on a Copilot feature set frozen in Jul 2020,
before conversational assistants. Not admitted, opening for the thesis: attitudinal data
about evaluation challenges is self-report — the paper cannot say how much verification
time actually buys in accuracy, only that developers feel it is draining (the exact
question the thesis pilot measures behaviourally); no calibration outcome is measured
against ground truth; the negativity-asymmetry statistic ("3 vs 1") is one participant's
impression, not an estimate; students — who use these tools to *learn* — are entirely
absent from both samples.

## Takeaway

For §2.6 this is the canonical empirical account of trust in AI code assistants: what it
rests on (ability/benevolence/integrity + situation), why it skews (no affordances,
intuition-based estimation, negativity asymmetry), and what developers want. For §2.3 its
verification-cost quotations are the qualitative seed of the thesis' problem statement —
developers abandon exactly the verification the tools demand, because it is draining. For
§2.7 the benevolence findings pre-register the education stakes: skill-atrophy anxiety and
the wish for a "sensei" are the learners' complaints before anyone has studied learners.
Its design implication is also the evidence panel's own design rationale: indicate where
uncertainty lies *and explain why*, rather than showing a score — and, per the paper's own
caution, expect new biases (uncritical acceptance of high-confidence flags) that only
behavioural measurement, like the pilot's, can detect.

## Snowball

Backward: Barke et al. 2022 "Grounded Copilot" (arXiv:2206.15000 — exploration vs
verification interaction modes, HIGH for §2.6); Mozannar et al. 2023 "Reading Between the
Lines" (arXiv:2210.14306 — modelling user behavior and *costs* in AI-assisted programming,
HIGH for §2.3); Liao & Sundar FAccT 2022 trust-affordances communication perspective
(doi:10.1145/3531146.3533182); Perry et al. 2022 insecure-code-with-AI-assistants
(doi:10.48550/arXiv.2211.03622, §2.6); Sarkar et al. 2022 mental models of Copilot
(arXiv:2208.06213); Cheng et al. 2024 TiiS online-community shaping of trust
(doi:10.1145/3651990, sibling); Vereschak et al. 2021 trust-measurement survey
(doi:10.1145/3476068, sibling of TrustMeasureReview). Forward: 201 OpenAlex citations to
triage later.
