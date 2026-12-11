# Denny2024 — reading notes (page-tagged)

Read 2026-12-12 via subagent full read of `lit/converted/Denny2024.md` (10 pp CACM layout: body pp. 1-9, refs pp. 9-10), main-agent spot-checks against converted text. Report language translated; all page tags refer to converter markers.

## Paper

- VENUE CORRECTION: this is a CACM viewpoint article, NOT an ITiCSE experiment — bib entry `@article{Denny2024}` correct: Denny, Prather, Becker, Finnie-Ansley, Hellas, Leinonen, Luxton-Reilly, Reeves, Santos, Sarsa; 'Computing Education in the Era of Generative AI'; CACM 67(2), February 2024, pp. 56-67; DOI 10.1145/3624720; arXiv 2306.02608. The ITiCSE 'Some Teaching Approaches...' paper by Denny is a DIFFERENT paper (would need separate download if ever wanted).
- 371 citations (per subagent OpenAlex check 2026-12-12 — main agent should re-fetch before summary header if precision matters).
- Type: not an experiment. Synthesis of the authors' own evaluation studies (Codex exam runs, Rainfall quiz tool) plus a discussion of CS1 challenges and opportunities. Authoritative framing citation for section 2.7, not primary evidence.

## Key numbers (secondary-sourced; cite to this paper's pages as displayed)

- p.3 — Codex on two real Python CS1 exams: 15.7/20 (78.5%) and 19.5/25 (78.0%); rank 17 of 71 students, top quartile (primary source Finnie-Ansley ACE'22 [15] — cite [15] if the number itself matters).
- p.3 — Rainfall autograder study: 7 variants × 50 answers = 350 submissions × 10 test cases = 3500 evaluations; mean score ≈ 50%.
- p.4 — AlphaCode syntax errors 11% Python, 35% C++ failed to compile [23]; 'as many as 20%' of intro tasks unsolved even with expert prompting — that figure is from Denny SIGCSE'23 [11], cite the primary if used.
- p.6 Table 1 (from Sarsa ICER'22 [33]): Copilot solutions 84.6% (203/240); executable 89.7% (182/203); tests present 70.8% (170/240); all tests pass 30.9% (51/165); full coverage of the passers 94.1% (48/51); ~80% of tasks novel for students.
- p.6 — Code explanation quality (code-davinci-001): 90% complete explanations, ~70% line-level correct.
- p.5 — Perry et al. CCS'23 [29] (verified: Perry/Srivastava/Kumar/Boneh, DOI 10.1145/3576915.3623157): novices with an AI assistant write MORE insecure code yet report GREATER belief in its security — the clearest published instance of confidence moving opposite to correctness.

## Argument structure

- §2 — over-reliance and academic integrity; plagiarism detection ineffective against AI-generated text [6].
- §8 — guardrails and 'Socratic tutor' direction: production tools hide errors, leaving novices defenseless when the AI errs [19]; call for tools exposing uncertainty.
- §9 'Where do we go from here' — CODE LITERACY as the central competency: reading, testing and verifying generated code; Welsh 'end of programming' framing rebutted; Meyer expects renewed need for specification and verification skills; editing code remains essential for novices; pedagogies: explicit prompt communication, specification-first tasks, renewed test-driven development.

## Quotes (verbatim, pages verified against converted text)

- p.9: "Without the skills to read, test and verify that code does what is intended, users risk becoming mere consumers of the generated content, relying on blind faith more than developed expertise."
- pp. 4-5: "Codex may suggest solutions that superficially appear correct but do not actually perform the task the user intended."
- p.4: "AI-generated solutions that exhibit a great deal of variation [15] leave no paper trail of communication with another human, produce similar results to outsourcing, and incur minimal cost."

## For this thesis

- Framing citation for 2.7: AI code assistants are now the default CS1 environment; code literacy = read/test/verify is the community-consensus response — the thesis operationalizes exactly this consensus as an experimental intervention (verification made available and gated).
- Perry et al. via p.5 is a direct warrant for RQ3's 'confident-but-mistaken' stratum in a programming population (novices + Copilot: confidence up, security down).
- Sarsa numbers (p.6): when tests exist, most passing student submissions pass them — supports using execution tests as accepted ground truth in the trial's verification arm.
- Not for: effect sizes, reliance measurement, calibration metrics — none measured here.

## Relevance scoring (final decision goes to main summary)

- construct 2 (over-reliance named, not measured); verification-as-cost 1 (framed as skill/burden, no effort measurement); code/LLM 5; method 1 (no experiment); education 5 → 14/20 MEDIUM — authoritative anchor for 2.7 framing, plus Perry-via-this-paper warrant.

## Snowball (verify before citing; refs [27]-[30] collapsed by conversion layout)

- [15] Finnie-Ansley et al. ACE'22 10.1145/3511861.3511863; [33] Sarsa ICER'22 10.1145/3501385.3543957; [11] Denny SIGCSE'23 10.1145/3545945.3569823; [19] Kazemitabaar CHI'23 10.1145/3544548.3580919 (IN bib as Kazemitabaar2023); [29] Perry CCS'23 10.1145/3576915.3623157 (Perry candidate for readings.md); [20] Leinonen arXiv 2304.03938; [31] Prather arXiv 2304.02491 (Prather2024 exists in bib); [8] Chen Codex 2021; [23] AlphaCode.
