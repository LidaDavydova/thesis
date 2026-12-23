# TrustMeasureReview

| Field | Value |
|---|---|
| Key | `TrustMeasureReview` |
| Authors | Spencer C. Kohn, Ewart J. de Visser, Eva Wiese, Yi-Ching Lee, Tyler H. Shaw |
| Venue | Frontiers in Psychology 12:604977 (2021-10-19) |
| Rank | Q1 journal (Frontiers) |
| Citations | 520 (OpenAlex, 2026-12-23) |
| Section | 2.2 |
| Tier | 1 — read in full |

## Contribution

An integrative narrative review that inventories **30 measures of trust in automation**
(TiA) — 16 self-report, 9 behavioral, 4 physiological — and maps every one of them onto
the Mayer et al. (1995) process model (propensity → perceived trustworthiness → trust
attitude → risk-taking → outcomes) instead of letting "trust" stay a monolithic label.
The audit finding: the field has enough validated instruments, yet still measures trust
badly — custom single-item scales dominate (31% of a prior sample), popular scales carry
positivity bias, and single behavioral measures are routinely declared to be "trust".
The reference guide's core prescriptions: pick the measure by the model component you
need, sample trust dynamically ("area under the trust curve"), and **establish convergent
validity with multiple measures**. For the thesis this is the methodological authority
for §2.2's measurement vocabulary and for pairing a behavioral reliance measure with a
self-report scale.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | The construct-to-measure mapping IS the paper: reliance, compliance, verification, delegation, decision time as distinct behavioral facets of trust (Tables 3-5, pp. 7-8) |
| Verification-as-cost | 4 | Verification defined as double-checking = distrust behaviour whose incentive «is often balanced by the cost of said verification: increased effort or lost time» (p. 13), plus the survey-cost result that a 6-item scale repeated raises workload itself by 18% (p. 18) |
| Code/LLM context | 1 | Driving, robotics, supervisory control; nothing on code or LLM assistants (whole corpus) |
| Experimental method | 4 | Systematic search (41,923 records, PsycINFO/ACM/IEEE, criteria list) but narrative curation by the lead author with adjudication, no inter-rater statistic, 2019-2020 cutoff (pp. 6-7) |
| Education relevance | 1 | No educational tasks; learning/trust development discussed abstractly (p. 10, Schaefer pre-post design) |

**15/20 — HIGH.** RQ link: supplies §2.2 the defensible definition layer (what reliance,
compliance and verification each are and which Mayer component they index) and licenses
the thesis' mixed measurement design — behavioral reliance/verification plus a validated
self-report scale, justified by the convergent-validity recommendation (p. 18, list item
5).

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | Integrative narrative review (Pautasso/Torraco tradition) (p. 6) |
| Search | PsycINFO 16,569 + ACM 6,458 + IEEE 18,896 = 41,923 records; June 2019 + follow-up June 2020 (p. 7) |
| Criteria | empirical, English, human-automation interaction, intended to measure TiA, reports significance testing (p. 7) |
| Growth | +27 from three exemplar reference lists; SME solicitation (4 SMEs, 300+ works, heavily redundant); robot scales admitted if ever applied to non-embodied automation (p. 7) |
| Yield | 30 measures categorized self-report / behavioral / physiological, Tables 3-5 (pp. 7-8) |
| Framing | every measure mapped to a Mayer et al. (1995) component rather than to "trust" (Table 1, Figure 1, pp. 3-6) |
| Coding | search and inclusion by lead author, exclusions adjudicated jointly; no κ reported (pp. 6-7, Author contributions p. 19) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Instrument inventory | 30 TiA measures: 16 self-report, 9 behavioral, 4 physiological | 7-8 |
| Custom scales dominate | prior sample: 31% of TiA measures were custom Likert/slider scales, most single-item | 18 |
| Jian Checklist caveats | less sensitive than alternatives, positivity bias; trust–distrust unidimensionality disputed | 11 |
| Self-report vs behavior | «self-report results do not consistently and perfectly align with actual trust behavior» | 11 |
| Verification as distrust proxy | double-checking advice «may represent a relatively objective measure of trust»; cost (effort, lost time) gates it; artificial 30-s penalties used to simulate cost | 13 |
| Compliance vs agreement | agreement counts only where the human assessed BEFORE the automation (Van Dongen & Van Maanen) | 12 |
| Reliance is passive | non-overriding of automatic control; workload confound — «busy participants may default to reliance out of a deficit of mental resources» | 13 |
| Behavioral ≠ trust | behavioral measures index Risk-Taking in Relationship, not the Trust attitude; «inverse problem in psychology» | 13-14 |
| Coupling mandate | behavioral measures «should be coupled with more direct measurements of trust such as self-report» | 14 |
| Survey cost | single-item scale matched 6-item NASA-TLX for workload, while repeated 6-item administration itself raised workload by 18% (Monfort et al.) | 18 |
| Five recommendations | face validity; contextualize in trust models; know what your measure captures; measures ≠ same facet; «Establish convergent validity with multiple measures» | 18 |
| Recommended physiology | eye tracking «highly recommended»; EDA/HRV advised against as primary measures | 17 |
| Trust>self-confidence ⇒ reliance | Lee & Moray: allocation strategy predicted by trust exceeding task self-confidence | 10 |

## Quotes

> "trust is too frequently poorly measured and new… measurement methods are being
> constantly created, often without validation or properly referencing prior works."
> (pp. 17-18, split across page break)

> "prior work found that 31% of reviewed measures used a custom Likert or slider scale to
> capture TiA, and most of these measures contained a single item" (p. 18)

> "Verification is the act of confirming the accuracy of a teammate's actions or
> recommendations and may precede compliance, reliance, or intervention. This act of
> double-checking the teammate's advice or monitoring their performance is an indication
> of distrust" (p. 13)

> "The incentive to verify before engaging in a trust behavior is often balanced by the
> cost of said verification: increased effort or lost time" (p. 13)

> "busy participants may default to reliance out of a deficit of mental resources" (p. 13)

> "Establish convergent validity with multiple measures" (p. 18)

## Limitations

Authors' own (pp. 7, 17-19): keywords excluded "machine"/"robot" (scale of results),
database-bound coverage, robot-origin scales admitted conditionally; single-item scale
efficacy unresolved; measures' cross-embodiment validity untested; trust models them-
selves partly empirically unsupported — they call for a new model built from measurable
components. Not admitted, opening for the thesis: the search (2019-2020) predates the LLM
wave entirely, so none of the 30 instruments has been validated against conversational
AI assistants whose advice is free-text and endlessly negotiable — the thesis measures
reliance on an LLM tutor with instruments designed for alert-following operators; the
review also has no inter-rater reliability for its own screening, and its "30 measures"
census is curated by the proposing authors of the very research tradition it critiques.

## Takeaway

For §2.2 this is the citation that legitimizes precise vocabulary: reliance (passive
non-override), compliance (active agreement), verification (double-checking, a *distrust*
signal whose rate is gated by its cost) are different behaviors of one Mayer process, and
declaring one of them "trust" without convergent evidence is unsound. The thesis can
therefore justify its measurement package directly from this review: a behavioral
reliance/verification measure + a validated self-report scale, convergent validity by
design, brief items extracted from established scales rather than bespoke (their explicit
recommendation). The verification-cost sentence (p. 13) is a human-factors pedigree for
the thesis' verification-as-cost framing, and Monfort's 18% survey-induced workload (via
their p. 18) is a ready caution for the pilot's questionnaire load. The workload
confound for reliance (p. 13) is the honest caveat the methodology chapter must own.

## Snowball

Backward: Mayer et al. 1995 (AMR — the construct model; fetch); Lee & See 2004 (trust
calibration; likely already cited in thesis — check); Van Dongen & Van Maanen 2013
(reliance framework — compliance-vs-agreement source); Bahner et al. 2008 IJHCS
(complacency, automation bias, training — sibling of the B6 corpus, HIGH); Yang et al.
2017 HRI (area-under-trust-curve, transparency); Kohn et al. 2020 (the 31% custom-scale
survey); Monfort et al. 2018 (single-item instrument parity + measurement cost).
Forward: 520 OpenAlex citations to triage later.
