# MetacogProgEd

| Field | Value |
|---|---|
| Key | `MetacogProgEd` |
| Authors | Dastyni Loksa, Lauren Margulieux, Brett A. Becker, Michelle Craig, Paul Denny, Raymond Pettit, James Prather |
| Venue | ACM Transactions on Computing Education 22(4), Article 39, pp. 1-31 (CrossRef, published 2022-12-31; received Jan 2021) |
| Rank | CORE A conference-journal (TOCE) |
| Citations | 141 (CrossRef); 206 (OpenAlex, 2026-12-23) |
| Section | 2.7 |
| Tier | 1 — read in full |

## Contribution

A theory-review of **63 programming-education papers (1993-2021)** that were coded «depth»
for their use of metacognition/self-regulation theory (seeded from Prather et al.'s 2020
ICER review, extended by ACM/TOCE/CSE searches and reverse snowballing; two-thirds
reviewer agreement, Cohen's κ = 0.74). It (a) fixes the vocabulary — metacognition,
self-regulation and self-regulated learning as three kinds of *cognitive control*; (b) maps
the four theories the corpus actually uses (Flavell, Bandura, Zimmerman, Pintrich) and the
four it should but does not (Boekaerts, Efklides, Winne & Hadwin, Hadwin's SSRL); (c) audits
how exemplar papers *use* theory — the recurring failure being that studies motivate with
SRL theory yet never measure or interpret it; and (d) catalogs the two computing-specific
theories (Xie et al.'s four-skill instruction theory, Loksa et al.'s six problem-solving
stages) with their experimental wins, including the test-case-before-coding scaffold that
the thesis' self-assessment stage directly generalises.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 4 | Metacognition/self-assessment is the construct the thesis prompts before asking students to verify AI output; overreliance itself is out of scope (pp. 3-4) |
| Verification-as-cost | 3 | Cognitive load frames measurement choices (think-alouds «inherently used during periods of high cognitive load», p. 8) and scaffolds are justified by lowering monitoring cost (pp. 17-18), but no verification-cost manipulation exists |
| Code/LLM context | 3 | Programming education throughout: CS1, automated assessment, test cases, compiler errors (pp. 15-19); corpus is 1993-2021, entirely pre-LLM |
| Experimental method | 3 | Systematic review with κ=0.74 depth-coding and full search transparency (including its own replication failures), but a qualitative theory audit, not an experiment (pp. 7-8) |
| Education relevance | 5 | The programming-education SRL corpus itself: Falkner's CS-specific strategy taxonomy, Lishinski's ICER path analysis, Prather/Craig/Denny scaffolds (pp. 8-19) |

**18/20 — HIGH.** RQ link: §2.7's theory warrant. The thesis asks students to state
confidence and reasoning before seeing AI output; this review is the citable evidence that
(a) such metacognitive prompts have measured effects in CS1 (Xie, Prather, Craig), (b) the
construct is well-defined and distinguished from self-efficacy, and (c) the field's own
audit demands that the *mechanism* be measured, not just the outcome — which is what the
pilot's process measures do.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Seed | 31 «depth» papers identified by Prather et al. 2020 ICER review (Appendix Table 1, p. 24) |
| Search | ACM DL (SIGCSE venues post-Nov-2019), TOCE, CSE — 139 candidate papers after deduplication (pp. 4-5) |
| Depth coding | 7 reviewers, 2 independent per paper, 12 disagreements (8%) (p. 7); κ = 0.74 «substantial agreement» (p. 8) |
| Snowball | Reverse snowball: 1,789 references, 1,519 unique, 163 cited >1 time; 47 cited ≥3 screened → +5 (p. 7) |
| Final corpus | 63 papers, 1993-2021, listed with venues in Appendix Tables 1-3 (pp. 24-29) |
| Transparency | Authors document search failures: only 24/31 seed papers re-returned by the same search; wildcard queries miss «self-regulated/-ulatory» variants (pp. 4-5) |
| Analysis | Theory-first exemplar deconstruction (§4-5): how each exemplar uses theory in motivation, method, results |

## Findings

| Finding | Value | Page |
|---|---|---|
| Corpus | 63 papers 1993-2021; κ=0.74 between two of seven coders; SIGCSE dominates venues | 6 |
| Construct vocabulary | metacognition = knowledge about cognition; self-regulation = the process; SRL = the applied package — together «types of cognitive control» | 3-4 |
| Theories in use | Flavell 1979, Bandura 1991, Zimmerman 2000, Pintrich 2000 dominate; MSLQ is the predominant instrument (17 papers, up to 12 items) | 7, 19 |
| Theories underused | Boekaerts (learning vs well-being as competing goals), Efklides MAMS (person×task, affect), Winne & Hadwin COPES feedback loop, Hadwin SSRL (social) | 20-22 |
| Audit verdict | 16 papers motivate with metacognition/SR but cite no framework; most measure outcomes, not the mechanism | 19 |
| Novice metacognition deficit | Parham think-aloud (n=11): debugging and goal-re-planning co-occurred in 12% of actions; students use far more coding schemata than metacognitive strategies | 15-16 |
| CS-specific strategies | Falkner & Falkner content analysis (85 students, 841 strategy mentions): goal-setting/planning most cited; zero keeping-records/rehearsing; CS-specific strategies like «algorithm complexity» | 11-12 |
| Strategy-vs-metacognition dissociation | Lishinski ICER path analysis (MSLQ at weeks 2/5/10, 7 projects): self-efficacy strongest, feedback loop; cognitive strategies can fail without metacognitive ones | 13-14 |
| Four-skill instruction works | Xie randomized experiment: labeling the four skills (trace/syntax-read/template-read/write) → more practice completed, fewer errors, deeper understanding measured by metacognitive post-test prompts | 17-18 |
| Six-stage guidance works | Loksa CHI 2016 coding-camp experiment: taught six stages + progress token → higher productivity, independence, self-efficacy, metacognitive awareness | 18 |
| Test-case scaffold (small) | Prather SIGCSE 2019: 21 students predicted random test-case output before coding vs 17 control — better completion/time/submissions, but underpowered (no significance test) | 18-19 |
| Test-case scaffold (large, bounded) | Craig ChEC (n=831 within-subject): pre-solving test cases cut submission attempts on the problem whose prompt students misread, no effect when the struggle was implementation | 19 |
| Feedback scaffold null | Hull & du Boulay SQL-Tutor: confidence-triggered motivational/metacognitive feedback — no significant learning gains (small n, short window) | 16-17 |
| Calibration precedent in corpus | Murphy & Tenenberg calibration study of data-structure knowledge; Lee & Liao confidence estimates on self-assessment quizzes | 24-25, 28 |
| LLM gap | Corpus ends 2021 — nothing about AI-assisted programming; SRL theory must meet LLM tutors untested | 22 |

## Quotes

> "because they are inherently used during periods of high cognitive load" (p. 8)

> "This behavior by novices is well known and underscores the need to explicitly teach
> metacognition to novice programmers as they learn domain knowledge" (p. 16)

> "most were focused on measuring student outcomes after a given intervention and did not
> measure self-regulation or metacognition, despite stating the theories as motivation for
> the work" (p. 19)

> "giving students test cases can help when the students are struggling to understand the
> problem prompt (Loksa stage 1), but not when the students correctly understand the task
> and struggle with the implementation (Loksa stages 4-5)" (p. 19)

> "the careful consideration of how the theories from other domains apply within a CS
> context is a missed opportunity to better understand our domain" (p. 20)

> "it is possible that computing-specific frameworks may be required in order to best apply
> metacognitive and SR theories in computing education contexts" (p. 22)

## Limitations

Authors' own (pp. 4-5, 19-20): search strategy not fully reproducible (only 24/31 seed
papers re-returned; wildcard blind spots), 2 corpus articles could not be located; depth
coding relies on reviewer judgment even after consensus; the review covers 2019-2021
extensions of the 2020 seed, so venue coverage is SIGCSE-heavy. Not admitted, opening for
the thesis: the review is explicitly *pre-LLM* (corpus to 2021) — SRL scaffolds have never
been tested against an AI that produces plausible answers *for* the student, exactly the
condition where «rely rather than learn» (StudentAgency) bites; exemplar effect sizes are
narrated, never pooled, and several flagship interventions (Prather 2019) were
underpowered; the calibration papers it cites (Murphy & Tenenberg; Lee & Liao) are listed
but not synthesized into the theory map, leaving self-assessment accuracy an untheorized
corner — the corner the thesis pilots occupy.

## Takeaway

For §2.7 this is the definitional backbone: metacognition ≠ self-regulation ≠ self-efficacy,
with the canonical citations (Flavell, Zimmerman, Pintrich) sourced through one review.
Its audit gives the thesis its methodological stance — prior work motivates with SRL but
measures only outcomes, so measuring the *self-assessment mechanism itself* is the
contribution. The test-case-before-coding lineage (Prather → Denny → Craig) is the closest
empirical ancestor of the thesis' prediction stage, and Craig's n=831 bound — helps when
the problem is understood wrongly, not when implementation fails — is the honest scope
condition to quote in the limitations. The «compute-specific frameworks may be required»
invitation licenses the thesis' framing of *AI-assisted* self-regulation as precisely such
a domain-specific application.

## Snowball

Backward: Prather et al. 2020 ICER predecessor review (HIGH — the seed of this corpus);
Loksa et al. 2016 CHI six-stage experiment (HIGH); Craig et al. 2019 ChEC n=831 test-case
study (HIGH, direct ancestor of the pilot's prediction stage); Murphy & Tenenberg 2005
calibration study (HIGH for self-assessment accuracy); Lee & Liao 2021 confidence
estimates on self-assessment quizzes (HIGH); Xie et al. 2019 four-skill instruction theory;
Panadero 2017 SRL six-model review. Forward: 206 OpenAlex citations to triage later.
