# Denny2024 — Computing Education in the Era of Generative AI

| Field | Value |
|-------|-------|
| Key | `Denny2024` |
| Authors | Denny, Prather, Becker, Finnie-Ansley, Hellas, Leinonen, Luxton-Reilly, Reeves, Santos, Sarsa |
| Venue | CACM 67(2), February 2024, pages 56-67; DOI 10.1145/3624720; arXiv 2306.02608 |
| Rank | Q1 general-audience computing magazine (venue-confirmed ACM archive) |
| Citations | 371 (OpenAlex, 2026-12-12) |
| Section | The programming education section — authoritative framing anchor |
| Tier | 1 — read in full |

## Contribution

A community-level synthesis by the leading CS-education research collective: what generative AI changes in introductory programming, what current assistants can and cannot do (their own Codex exam and Rainfall autograder evaluations), and the proposed response — code literacy as reading, testing and verifying generated code, with guardrails and Socratic-tutor interfaces (pp. 1-9).

## Relevance

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match | 2 | Over-reliance named and argued (section 2.3, p. 4), never measured (p. 9) |
| Verification-as-cost | 1 | Verification framed as a skill and burden, no effort measurement (pp. 6, 9) |
| Code/LLM context | 5 | Intro-programming with LLM assistants throughout (pp. 1-9) |
| Experimental method | 1 | Synthesis of small own evaluations plus discussion, no controlled experiment (pp. 3-6) |
| Education relevance | 5 | Written precisely for this context, authoritative in it (pp. 1-9) |

**14/20 — MEDIUM.** The framing anchor for the programming-education section: the community consensus that verification skill is the required competency, which the thesis then operationalizes as a gated experimental intervention instead of a curriculum aspiration. Also the clearest published instance of confidence moving opposite to correctness in a programming population (Perry et al., discussed on p. 5), which warrants the confident-but-mistaken stratum of RQ3.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Viewpoint article synthesizing the authors' own evaluation studies plus field evidence (pp. 3-6) |
| Validation | Numbers are secondary-sourced with explicit primary citations; no new controlled data (pp. 3-6) |
| Subjects | Their prior studies: Codex run on two real CS1 Python exams; Rainfall autograder grading mass submissions (p. 3) |
| Metrics | Exam scores and class ranking; autograder pass rates; assistant code quality tallies (pp. 3, 6) |
| Evidence | Illustrative effect sizes, not reliance measurements (pp. 3-6) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Codex reached top-quartile CS1 performance | scores 78.5% and 78.0% on two real exams; rank 17 of 71 (secondary from Finnie-Ansley, displayed p. 3) |
| Autograder study showed near-half marks | Seven solution variants generated 50 times each — 350 responses graded against test cases, mean around half marks (p. 3) |
| Assistant code frequently compiles but fails tests | Sarsa tally: most solutions present and executable, few pass all provided tests, displayed p. 6 |
| Explanation quality is not correctness | most explanations complete, roughly two-thirds of line-level claims correct (secondary, p. 6) |
| Novices plus assistant: security down, confidence up | Perry et al., discussed p. 5 — confidence inverse to correctness |
| Central competency proposal | code literacy: read, test, verify generated code (p. 9); specification-first and renewed TDD pedagogies (pp. 7-8) |

## Quotes

- "Without the skills to read, test and verify that code does what is intended, users risk becoming mere consumers of the generated content, relying on blind faith more than developed expertise." (p. 9)
- "Codex may suggest solutions that superficially appear correct but do not actually perform the task the user intended." (pp. 4-5)
- "AI-generated solutions that exhibit a great deal of variation [15] leave no paper trail of communication with another human, produce similar results to outsourcing, and incur minimal cost." (p. 4)

## Limitations and threats

Authors' own: it is a viewpoint synthesis; numbers are quoted from cited primaries (the paper's own display pages are used here, with primaries named in the notes); model capabilities move under the writing (p. 4).

Not admitted: the consensus it states — teach students to verify — presumes students can and will verify, with no measured verification behaviour and no account of when verification is worth its cost; the community answer is competence in the large, while nothing in the article prices the effort of verification per decision or proposes making the evidence available conditionally. This is the opening: the thesis takes the same competency as its outcome variable and engineers the condition under which it gets exercised, measuring accuracy and verification effort jointly.

## Takeaway

Denny et al. give the education section its authoritative vocabulary and its mandate: AI assistants are the default CS1 environment; superficially-correct code is the expected failure mode; the required skill is read-test-verify literacy. The thesis converts this programmatic consensus into an experiment — a verification gate that makes execution evidence available where confidence predicts unverified acceptance — and its confident-but-mistaken stratum inherits its strongest programming-population warrant from the Perry study as discussed here.

## Snowball

- Backward (verify before citing): Finnie-Ansley ACE'22; Sarsa ICER'22; Denny SIGCSE'23 (the twenty-percent figure is from there, cite primary); Perry CCS'23; Kazemitabaar CHI'23 (already in bib); Prather (already in bib as Prather2024); Leinonen arXiv 2304.03938.
- Forward: OpenAlex citing list not run.
