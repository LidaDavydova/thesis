# Cambaz2024 — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Cambaz2024.md` (12 pp: body pp. 1-10, refs pp. 10-11, appendix p. 12). pp. 1-5 read earlier (SLR protocol + RQ1 tables), pp. 6-12 this session.

## Paper

- Cambaz, Doga and Zhang, Xiaoling (bib entry authors; the paper's own threats section says the review was conducted by one person within 9 weeks — supervisor Zhang is co-author). 'Use of AI-driven Code Generation Models in Teaching and Learning Programming: a Systematic Literature Review', SIGCSE '24 (55th ACM Technical Symposium V.1), DOI 10.1145/3626252.3630958, 153 citations (OpenAlex 2026-12-12). Origin: Bachelor thesis, Delft University of Technology, June 24 2023, published as full paper.
- pp. 1-3 — Method: systematic literature review per Kitchenham & Charters [11]; ACM DL + Scopus + Google Scholar; search 08/05/2023; 162+79 records, 217 after merge, 36 screened, 21 eligible papers 2018-2023; RQ1 practices, RQ2 model characteristics, RQ3 evaluation indicators, RQ4 risks/aspects.
- pp. 4-5 (read earlier) — RQ1 teaching practices: exercise/assignment/test-case generation, Parsons problems, grading assistance (up-to 85% grading-effort reduction reported via ref), feedback generation; learning practices: personalized exercises, exemplar/alternative solutions, error clarification, virtual-tutor dialogues; all papers stress MANUAL REVIEW of AI output; tools: Robosourcing, Coding Steps (beginner Python web app), MMAPR bug repair.

## RQ2 models (pp. 6-7)

- p. 6 — All 21 papers use OpenAI GPT family: six Codex, three GitHub Copilot (Codex-powered), one GPT-3, one GPT-3+3.5, several ChatGPT, only one GPT-4, four unspecified.
- p. 6 — Ten empirical studies; models produce well-structured accurate solutions for assignments but with limitations; ChatGPT study with 24 students: higher scores in less time, inaccuracies prevented perfect scores [17]; average code accuracy 85.42% generating from problem descriptions, adjustments still required for error-free compilation [18].
- p. 6 — Finnie-Ansley et al. [7]: Codex on 23 CS1 programming questions, 10 solved first attempt, rank 17 out of 71 students, top quartile (same study Denny2024 reports as exams 15.7/20).
- p. 7 — Sarsa et al. [19]: Codex explanations cover approximately 90% of the code but contain inaccuracies in about 67.2% of explanation lines; errors usually minor for instructors; Codex stuck at line-by-line explanations despite priming for high-level descriptions.
- p. 7 — Generated exercises required adjustments: statements missed corner cases, many lacked tests or had flawed ones.

## RQ3 indicators (pp. 7-8)

- Table 3 (p. 8) — Exercise quality metrics from Denny [5]/Sarsa [19]: Sensibleness, Novelty, Topicality, Readiness for Use (qualitative Yes/No/Maybe); quantitative: Executability of sample solutions, Automated Tests pass, Statement Coverage. Explanation metrics: Presence and Frequency of Mistakes, Completeness, Accuracy of Explained Lines.
- p. 7 + Appendix p. 12 — Kazemitabaar et al. [10] learner-behavior metrics: completion rate, per-task correctness/completion time/encountered errors (syntax/data-type/semantic), percentage of code written by Codex, Jaccard similarity of final submission to Codex code. (Kazemitabaar2023 is a bib key already — uncited; Cambaz synthesizes it.)

## RQ4 risks (pp. 7-9)

- p. 7 — Academic integrity: 11 papers; AI code diverse in structure, resistant to standard plagiarism detection, no communication trail; assessment validity undermined [8]; mitigations: revise integrity policies, clear guidelines, student training [17], detection research + creative-use curricula [9].
- p. 7 — Over-reliance: 8 papers. Quote (Prather et al. [15] as rendered p. 7): "over-reliance on tools like Copilot could possibly worsen a novice's metacognitive programming skills and behaviors". Becker et al. [1]: embedded IDE suggestions may make students skip careful reading of problem statements; loss of creativity [17], laziness [18]; barrier to critical thinking and problem-solving [18, 9].
- p. 7 — Accuracy/reliability: 5 papers. ChatGPT generates non-existent rules/equations, "unreliable, untraceable, and unverifiable answers" [17 as rendered]; errors in arithmetic and deduction while providing excellent explanations [6]; students accept false information as true [9]; Codex recommends syntactically incorrect code with undefined variables; "solutions may seem correct at first glance but may not actually fulfill the intended task" [1 as rendered]. Mitigation [9]: educate students in critical evaluation and "strategies for exploration, investigation, and verification".
- pp. 7-8 — Beginners: incorrect/poor-style model solutions adopted as conventions [7]; Codex's customized nature raises perceived credibility; generated style more advanced than typical novices [1].
- p. 8 — Ethics: harmful bias (5 papers), licensing/attribution of trained-on public code (2 papers).

## Future + Discussion (pp. 8-9)

- pp. 8-9 — Assessment redesign: contextualized, specific, applied tasks [6, 7]; shift from detection to integration [4]; course focus shifts from syntax to algorithms, prompt engineering, code evaluation, debugging [1, 13]; transitional period: strong core concepts before introducing tools [6, 8] — "programming education is still crucial for individuals to effectively use code generation tools" (p. 9).
- p. 9 — Discussion: tools "are only assistive and cannot replace a teacher" (p. 9); Coding Steps shows control mechanisms preventing over-utilization; for novices: tailor prompts to limit huge code chunks, impose constraints preventing direct use of generated code (p. 9); limitations must be communicated so students "do not consider the generated answers as the hard truth" (p. 9); RQ1 practices "repetitive and lacked depth" — shallow proposals often not empirically backed.

## Limitations / threats (pp. 9-10)

- p. 9 — 9-week time frame, SINGLE author (no collaborative review), dynamic field (results tied to 2023 model versions), English-only corpus, author "does not possess expertise in programming education or LLMs".
- p. 10 — Some included papers are non-peer-reviewed preprints; calls for re-review once more peer-reviewed work exists.

## For this thesis

- Section 2.7 synthesis anchor: the education-side map of AI code assistant practices/risks — cite for the landscape and especially for the over-reliance theme (8 of 21 papers) rather than for quantitative claims.
- Prather metacognition quote (p. 7) bridges 2.7 and RQ3: novice metacognitive skills degrade exactly where the thesis measures per-trial confidence — with the honest caveat that this is a hypothesized risk in a review, not measured evidence.
- "seem correct at first glance but may not fulfill the intended task" (p. 7) = education-side echo of EvalPlus false-confidence claim — supports the trial's design choice of execution-based, not reading-based, verification evidence.
- Mitigation consensus (critical evaluation + verification strategies teaching) = current practice is teaching-verification-in-the-large; the thesis offers a per-trial mechanism — contrast for gap paragraph.
- HONEST WEAKNESS: bachelor thesis, single author, no expertise claim, preprint-heavy corpus → cite as secondary synthesis; for load-bearing numbers go to the primary papers it reviews (Kazemitabaar2023 in bib; Sarsa, Prather, Finnie-Ansley not).
- Scoring: construct 1, verif-cost 2, code 5, method 1, education 5 = 14/20 MEDIUM (anchor for 2.7 despite method weakness — unique synthesis value).
