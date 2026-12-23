# AutomationBiasReview

| Field | Value |
|---|---|
| Key | `AutomationBiasReview` |
| Authors | Giuseppe Romeo, Daniela Conti |
| Venue | AI & SOCIETY 41(1):259–278 (Springer; published online 3 Jul 2025, issue year 2026) |
| Rank | Q1 journal (Springer) |
| Citations | OpenAlex 599; CrossRef 289 (2026-12-23; both implausibly high for a mid-2025 paper — recorded as reported) |
| Section | 2.2 |
| Tier | 1 — read in full |

## Contribution

A PRISMA 2020 systematic review of 35 quantitative experimental studies (2015–2025, two
reviewers, Cohen's κ = 0.95, ~19,774 participants pooled) that reconstructs **automation
bias** — overreliance on AI advice, errors of commission, compliance and validation
failures — as a socio-cognitive phenomenon across medicine, security, finance, HR and
public administration, and asks five RQs: what drives it (RQ1), how it interacts with
other biases (RQ2), whether explainability mitigates it (RQ3), whether AI literacy is
necessary (RQ4), what individual differences matter (RQ5). The verdict is blunt:
explanations alone do not mitigate automation bias; **user engagement — verification
effort under appropriate cognitive load — is the only demonstrated debiasing lever**, and
accountability appeals are empirically unsupported. For the thesis this is the review-level
citation that frames overreliance (§2.2) and licenses the verification-cost argument (§2.3).

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Automation bias/overreliance is the construct itself; agreement-with-incorrect-AI, switch-to-AI and weight-of-advice operationalisations enumerated (pp. 4-7) |
| Verification-as-cost | 5 | Verification intensity is the debiasing lever (Kupfer), verification's cognitive load is the design target (Fig. 2, p.12), explanation complexity/verifiability modulate reliance (pp. 12, 15-16) |
| Code/LLM context | 1 | Healthcare-heavy corpus (11/35) plus security/HR; no LLM-assistant or code task in the corpus (pp. 6-7, Table 4 p.13) |
| Experimental method | 4 | Rigorous PRISMA review with κ=0.95 and full query strings, but narrative synthesis — no meta-analysis, and the review synthesises others' experiments (pp. 5-6) |
| Education relevance | 1 | No education domain in the corpus; AI literacy appears only as a training suggestion (pp. 9, 19) |

**16/20 — HIGH.** RQ link: gives §2.2 its integrative citation (AB ≡ overreliance,
commission errors) and supplies §2.3's core warrant: verification effort reduces
complacency while explanations and accountability mandates do not — exactly the bet the
evidence panel makes.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | PRISMA 2020 systematic review; PICo-formulated Boolean queries per database (p. 5) |
| Sources | SCOPUS, ScienceDirect, PubMed, Google Scholar (collected May 2025); peer-reviewed journals Jan 2015–Apr 2025, English, quantitative-experimental (p. 5) |
| Screening | Two independent researchers, Cohen's κ = 0.95; excluded preprints, conferences, reviews, qualitative studies (pp. 5-6) |
| Pilot | Query validated on 5 benchmark AB studies → 31 hits, 3 retrieved → query repaired (p. 6) |
| Yield | 35 studies, 21 journals, healthcare 11/35 = 31.4%; ~19,774 participants total (pp. 6-7) |
| AB measures | Agreement with incorrect AI advice (most used), switching answer to AI, weight of advice (p. 7) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Corpus | 35 studies, 21 journals; healthcare 11/35 (31.4%); 2023-2024 = 10 each (28.5%) | 6-7 |
| Pooled participants | ~19,774 across 35 studies | 7 |
| Inter-rater agreement | κ = 0.95 | 6 |
| Inexperienced professionals capitulate to wrong AI | ECG accuracy 84.86→41.66% (fellows), 86.38→27.43% (non-fellows) on incorrect automated diagnoses (Bond et al.) | 7 |
| Experience is protective but never immune | mammography accuracy on incorrect AI: 79.7→19.8% unexperienced, 81.3→24.8% moderate, 82.3→45.5% experienced (Dratsch et al.) | 7 |
| Aversion coexists with reliance | radiologists rated AI advice lower (algorithm aversion) yet followed it; no-uncertainty AI over-trusted by less experienced (Gaube et al.) | 7 |
| Learned AI trust transfers | overreliance unique to AI vs human teammates; trust learned about one AI transfers to another system (Duan et al.) | 7 |
| Dispositional trust path | dispositional trust → situational trust → overreliance; trust up to 24.1% of reliance variance (Küper et al.) | 7, 9 |
| Situational beats dispositional | contextual trust cues outweigh trait propensity (Klingbeil et al.) | 7 |
| AI-literacy inverted-U | minimal literacy → aversion; moderate literacy → overreliance (Dunning-Kruger); extensive → balanced reliance (Horowitz & Kahn) | 9 |
| Explainability verdict | no XAI intervention eliminated AB; complex explanations add cognitive load, simplistic ones are followed uncritically, explanations reinforce unwarranted trust | 8, 15 |
| CFF works but is disliked | cognitive forcing reduced overreliance more than explanation/uncertainty, at preference and demand cost (Buçinca et al.) | 8-9 |
| Verification intensity lever | higher verification intensity → better accuracy; error awareness raised verification, responsibility emphasis did not; aggregated views cut verification effort (Kupfer et al.) | 9, 12 |
| AI-first vs human-first | AI presented first anchors compliance; human-first risks complacency when AI confirms (Cabitza et al.; Agudo et al.) | 8-9 |
| Accountability null | no evidence that accountability instructions reduce overreliance | 12, 16 |

## Quotes

> "explanations may increase perceived system acceptability, they are often insufficient
> to improve decision accuracy or mitigate AB. Instead, user engagement emerges as the
> most feasible and impactful point of intervention." (p. 1)

> "increased verification effort has been shown to reduce complacency toward AI
> mis-recommendations." (p. 1)

> "efforts should focus on addressing the cognitive load generated by the verification
> process itself" (p. 12)

> "a certain level of cognitive effort, though potentially reducing user preference, can
> enhance critical engagement and reduce overreliance on AI" (p. 16)

> "Ultimately, the goal of explainability should not merely be to increase transparency,
> but to ensure that explanations actively foster critical thinking, support informed
> decision-making, and counteract cognitive biases, rather than reinforcing them" (p. 17)

> "pro-hoc systems withhold interpreting the case and instead present analogous prior
> cases, both supportive and contradictory, in relation to the user's initial assessment"
> (p. 17)

## Limitations

Authors' own (pp. 5, 19): journal-only, English-only, quantitative-experimental-only
sample; the query strategy admits low sensitivity (missed AB studies under other labels);
no cross-cultural coverage though cultural moderation is flagged; risk of publication
bias unassessed. Not admitted, opening for the thesis: narrative synthesis without meta-
analysis — effect directions are aggregated but effect sizes never pooled, so "experience
is protective" has no quantitative warrant; the 35 studies differ wildly in task, advice
format and AB measure, yet get one narrative; the corpus predates conversational LLM
assistants entirely (cutoff Apr 2025), so nothing here speaks to dialogue-style AI — the
thesis' LLM-tutor setting sits outside the reviewed evidence, which is precisely the gap
§2.2-2.3 can claim.

## Takeaway

For §2.2: cite as the integrative source that automation bias, automation complacency and
LLM-era overreliance describe one construct with stable operationalisations
(agreement-with-incorrect, switch-to-AI, weight of advice) — and that the field's own
review found explanations insufficient. For §2.3: the review endorses the thesis'
direction of attack twice — verification effort is the lever, and the design target is
verification's *cognitive load*, not the transparency of the model. Pro-hoc (supportive +
contradictory cases around the user's own prior judgement) is the named precedent closest
to the evidence panel; human-first sequencing is what the pilot's independent stage
implements. Two cautions to carry into the thesis text: accountability appeals ("the
student owns the decision") have no empirical support and must not be sold as mitigation;
AI literacy has a Dunning-Kruger band where it makes overreliance worse — training users
to trust-calibrate is not a free win.

## Snowball

Backward: Buçinca et al. 2021 cognitive forcing (already in repo); Kupfer et al. 2023
Frontiers in Psychology (verification intensity — HIGH for §2.3); Horowitz & Kahn 2024
Int. Studies Quarterly (AI-literacy inverted-U — HIGH for §2.2); Lyell & Coiera 2017
JAMIA (automation bias in information retrieval design); Cabitza et al. 2024 Artificial
Intelligence in Medicine (pro-hoc systems — HIGH, direct evidence-panel precedent);
Steyvers & Kumar 2024 JAIR (human-AI decision-making: three challenges). Forward: 599
OpenAlex / 289 CrossRef citations to triage later.
