# WhoValidates

| Field | Value |
|---|---|
| Key | `WhoValidates` |
| Authors | Shreya Shankar, J.D. Zamfirescu-Pereira, Björn Hartmann, Aditya G. Parameswaran, Ian Arawjo |
| Venue | UIST 2024 — Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology (article 76); read as arXiv:2404.12272 v1 |
| Rank | CORE A* conference (UIST) |
| Citations | 469 (OpenAlex, 2026-12-23); CrossRef records 190 |
| Section | 2.4 |
| Tier | 1 — read in full |

## Contribution

EvalGen, a mixed-initiative assistant that aligns LLM-generated evaluators (Python assertions or LLM-as-grader prompts) with a developer's own grades of LLM outputs, and the *criteria drift* finding: «users need criteria to grade outputs, but grading outputs helps users define criteria» — criteria are not independent of the outputs being judged, so validation of the validators can never fully settle (p.1-2).

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 4 | Not trust/confidence per se, but validation of LLM output quality and when to trust an automated evaluator — the verification construct of §2.4, incl. humans distrusting their own grades on human-hard criteria (p.10) |
| Verification-as-cost | 4 | Verification effort explicitly engineered and priced: grading reuses «some time they would have spent waiting anyway» (p.5), budget fixed at 16 grades out of 80-100 outputs (p.6-7) |
| Code/LLM context | 5 | LLM pipelines end to end: GPT-3.5/GPT-4, code assertions, NER on tweets, LLM-as-judge debate (p.5-7) |
| Experimental method | 3 | Offline comparison on two real pipelines vs SPADE plus qualitative N=9 expert study; no controlled hypothesis test (p.6-7) |
| Education relevance | 1 | Only the rubric-updating echo in §8.1; no participants or pedagogy |

**17/20 — HIGH.** Directly supports the §2.4 claim that validation of LLM output is an open cost the user pays, and supplies the asymmetry this thesis exploits: humans cannot fully validate an LLM-based evaluator, yet grades are «a noisy yet informative signal» (p.5) — exactly why the pilot shows evidence only when the user is unsure rather than expecting users to validate everything.

## Method and validation

| Element | Value | Page |
|---|---|---|
| System | EvalGen inside ChainForge: generate criteria → candidate assertions (GPT-4) → grade outputs while implementations generate → report card (coverage, false failure rate) → run on all outputs | 5-6 |
| Alignment metric | Harmonic mean of coverage and false failure rate vs human grades | 5-6, App A.3 |
| Offline benchmark | Medical (84 transcripts, 68% good) and product (100 Amazon SEO descriptions, 51% good) pipelines, GPT-3.5-Turbo outputs, two authors as ground truth; SPADE baseline | 6-7 |
| Grade budget | 16 graded outputs per pipeline «instead of all 80-100» | 7 |
| User study | N=9 industry practitioners, 45-75 min Zoom, NER-on-tweets task with GPT-3.5-Turbo, think-aloud, open+axial coding | 7 |

## Findings

| Finding | Values | Page |
|---|---|---|
| EvalGen matches or beats SPADE's alignment with fewer assertions from 16 grades | medical: 3 vs 5 assertions, alignment 48.29% both; product: 4 vs 9, coverage 0.73 vs 0.49, alignment 66.46 vs 54.35 | 7 |
| SPADE only viable at unrealistic false-failure tolerance on noisy task | FFR 40% needed on product pipeline | 6-7 |
| Alignment scores act as verification scaffolding | «seeing alignment scores helped participants cull assertions that were unaligned rather than blindly trusting them» | 8-9 |
| Self-reported agreement with assertions is mixed | Table 2 ratings (1-7): 6,5,3,4,5,3,1,2,5; low scores traced to uncertainty in participants' own grades | 9-10 |
| Criteria drift, two forms | adding criteria on newly seen bad outputs (5/9); reinterpreting existing criteria to fit LLM behavior (2/9) | 9-10 |
| Tacit criteria make alignment person-dependent | same hashtag assertion judged aligned by P5, unaligned by P9 | 10-11 |
| Trust boundary of code evaluators | P7: reads code «10 lines or less», beyond that unclear | 11 |
| Authors' own limitation | two pipelines, N=9 experts, no deployment phase observed | 12 |

## Quotes

- «Asking the developer to grade some outputs, using some time they would have spent waiting anyway, is the key idea behind our design» (p.5)
- «seeing alignment scores helped participants cull assertions that were unaligned rather than blindly trusting them» (p.9)
- «For something that’s like 10 lines of code or less, I’ll look at [the code]... This is where it gets a bit unclear» (P7, p.11)

## Limitations

Authors admit: two pipelines, nine expert participants, no longitudinal deployment (p.12). Not admitted, useful here: participants graded their own task only, so the grade-noise-vs-effort trade-off is measured only at N=9 and never as a function of confidence — the thesis's confidence-conditional verification policy is precisely the variable this line of tooling leaves out; the mixed Table 2 agreement also shows a validation UI can leave users unsure, which motivates gating evidence on measured confidence rather than assumed competence.

## Takeaway

Validation of LLM outputs costs graded examples even for experts, criteria drift means the cost never settles, and humans partly outsource the check to whatever score the tool displays. For §2.4 this is the strongest available evidence that *who validates the validators* is unresolved; for §2.5 it shows an alignment signal changes what users bother to check — same mechanism the adaptive evidence panel manipulates deliberately, only gated on the user's confidence instead of the evaluator's.

## Snowball

Backward: SPADE (Shankar et al. 2024, arXiv:2401.03038) check-then-fetch; AutoCalibrate / «Calibrating LLM-based evaluator» (Liu et al. 2023, arXiv:2309.13308) check-then-fetch; GradeScope (Singh et al. 2017, L@S) — scalable grading, rubric-in-flux echo, education link for §2.7, check-then-fetch; Zamfirescu-Pereira et al. 2021 «How to Not Test the Code» (in natural language, [57]) check repo; Buçinca et al. 2021 [3] already in repo.
Forward: not checked yet (Google Scholar for the student). Published version exists — UIST 2024, DOI 10.1145/3654777.3676450, 1-14 pages (CrossRef, queried 2026-12-23); the summary was written from the arXiv v1 preprint.
