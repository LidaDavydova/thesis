# Liu2023EvalPlus — reading notes (page-tagged)

Read 2026-12-12 from `lit/converted/Liu2023EvalPlus.md` (arXiv:2305.01210v3, 30 Oct 2023; NeurIPS 2023 D&B track). 15 page markers; full paper read.

- Body: pages 1–10 (Abstract/Intro p1–2; Approach p2–5; Evaluation p6–9; Related Work p9–10; Conclusion/Future Work p10; Acknowledgements p10).
- References: pages 11–14 (refs [1]–[76]).
- Appendix: page 15 only (Table 5 model overview + §A Detailed Experimental Setup incl. Test oracles).

## Core claim — pass@k is overestimated (page-tagged)

- [p1, Abstract] EvalPlus augments a given evaluation dataset with large amounts of new test-cases produced by an automatic test-input generator powered by BOTH LLM- and mutation-based strategies. Extends HumanEval's test-cases by 80× to build HumanEval+ (HUMANEVAL+).
- [p1] Across 26 popular LLMs (e.g. GPT-4, ChatGPT), HumanEval+ catches significant amounts of previously undetected wrong LLM code, "reducing the pass@k by up-to 19.3-28.9%".
- [p6] Per-metric headline drops (over the evaluated models): up to 23.1% for pass@1* (greedy), 19.3% for pass@1, 24.9% for pass@10, 28.9% for pass@100. Almost all pass@k results "consistently drop" vs base HumanEval across all models/sizes/k.
- [p6] Named model drops (pass@1* unless noted): CodeGen-16B 18.5%; CodeLlama-34B 17.6%; StarCoder 14.1%; ChatGPT 12.6%; GPT-4 13.1%.
- [p1, p8] Mis-ranking from test insufficiency: on original HumanEval, both 34B WizardCoder-CodeLlama and Phind-CodeLlama were deemed no better than ChatGPT (pass@1*); on HumanEval+ the ranking is corrected and the two open-source models actually outperform the proprietary ChatGPT. Other reversals on HumanEval+: SantaCoder-1B surpasses INCODER-6.7B; VICUNA-7B outperforms INCODER-1.3B. [p8]

## How the 80× test augmentation actually works

- [p2, p3] Pipeline (Fig. 2): prompt ChatGPT with (i) the ground-truth solution to inspect, (ii) existing test inputs as demonstration, and (iii) a specialised instruction to "come up with interesting inputs" → high-quality seed inputs (corner cases within valid input structure); then type-aware mutation to scale up; differential testing (LLM output vs ground-truth output) is the oracle. NOTE: ChatGPT generates test INPUTS only — it does NOT generate oracles/assertions; correctness is decided by cross-checking against the ground-truth implementation (differential testing), NOT by an LLM-as-judge test-vs-spec step.
- [p4, Table 1] Type-aware mutations per type: int/float ±1; bool random boolean; NoneType None; List remove/repeat a random item, insert/replace item with recursive Mutate(item); Tuple/Set = mutagenic List; str remove/repeat/replace sub-string; Dict remove key-value pair, update value, insert mutated key→value. Ingredient mechanism reuses appeared data fragments to satisfy semantic constraints.
- [p6] Per task: ~30 ChatGPT seed inputs from 3 separate prompts, then type-aware mutation generates 1000 additional inputs with a one-hour budget → 80× unique test-cases.
- [p4, p5, p6] Human filtering / contracts: invalid inputs that violate the program's input precondition are filtered out via program input contracts — hand-written assertions (programming-by-contract, §2.3). 83 of the 164 HumanEval tasks are annotated with hand-crafted contracts. (This human-in-the-loop contract authoring + manual re-implementation of ground-truths is the "manual filtering of wrong tests / human verification" precedent; it is not LLM-as-judge.)
- [p6] Test oracle correctness hygiene: authors found over 10% of original HumanEval ground-truths incorrectly implemented, so all ground-truths were carefully re-implemented and tested for HumanEval+.

## HumanEval vs HumanEval+ numbers per model (page-tagged)

- [p6, Table 2] Tests per task: HumanEval avg 9.6, median 7.0, min 1, max 105; HumanEval+ avg 764.1, min 12, max 1100; HumanEval+-MINI avg 16.1, median 13.0, min 5, max 110. (Table 2 is partially scrambled in the ASCII conversion — only these clearly paired cells are relied on; HumanEval+ median in that table is not trustworthy.)
- [p8, Table 4 caption] Average #tests of original HumanEval and HumanEval+ given as 9.6 and 774.8 respectively (the paper itself is slightly inconsistent: 764.1 in Table 2 vs 774.8 in Table 4 caption).
- [p7 Table 3 / p8 Table 4 "Ref. pass@1" column] The only cleanly readable base/+extra pass@1* pairs (greedy) are GPT-4 88.4 → 76.2; ChatGPT 73.2 → 63.4; StarCoder 34.1 → 29.3. Table 3 (full per-model pass@k grid) is heavily ASCII-obfuscated by the PDF conversion — row labels and numeric rows are misaligned, so per-model digits other than the three above are NOT quoted (do not guess digits from it).

## Inflated-scores mechanism

- [p2, Fig. 1] A logically flawed ChatGPT solution for HumanEval #58 (`common_elements` converts the sorted list to a set, losing sort order) still passes ALL base HumanEval tests → misconsidered correct due to testing inadequacy. This is the concrete mechanism: too few + too simple tests let wrong code slip through.
- [p2] Two named benchmark limitations: (1) Insufficient testing — on average fewer than 10 tests/problem, too simple to explore functionality/corner cases; (2) Imprecise problem descriptions — vague docstrings (no input-domain or exception spec) make capable LLMs be misjudged as incapable.
- [p5, §2.2] Test-suite reduction as set-cover: keep a subset preserving (a) branch coverage, (b) killed mutants (mutation testing), (c) killed LLM samples (empirically falsified wrong samples, leave-one-out cross-validation), or all three merged.
- [p8] HumanEval+-MINI: reducer minimises avg 764.1 → 16.1 tests/task (47× smaller) yet reproduces almost the same pass@1* drop. Empirical LLM sample killings are the most effective single criterion (matching the full approach but using more tests); coverage and mutation analysis appear unnecessary on top of sample killings but "serve as the base guarantees for the theoretical test adequacy".
- [p8, p9, Fig. 3] Pass-rate gap between HumanEval and HumanEval+ spans problems of all difficulty levels; hardest tasks involve multiple conditions, completeness (e.g. negatives), reasoning (Tribonacci), efficiency.

## Data sheet / artifact availability

- [p1, p10] Tools, enhanced datasets and all LLM-generated code open-sourced at github.com/evalplus/evalplus. [p10] EvalPlus PyPI package installed >6k times in 5 months; public leaderboard at evalplus.github.io/leaderboard.html.
- [p15, Appendix A] Sampling: 200 programs/model at temperatures {0.2,0.4,0.6,0.8} + greedy (zero temp); ≤512 new tokens, EOS truncation; ChatGPT repeats descriptions so token limit raised 512→1024 for ~11% of long-description tasks; ChatGPT/GPT-4 via OpenAI API, CodeGen-6B/16B via FauxPilot/FasterTransformer, rest via HuggingFace transformers; instruction-wrapped prompts for ChatGPT/GPT-4/WizardCoder-CodeLlama.
- [p15] Test oracles: exact match by default; float tolerance = absolute diff within degrees annotated in HumanEval or 1e-6 if none. Timeout per test-case = max(200 ms, 4×t_gt) (replacing HumanEval's 3 s whole-suite timeout).
- [p15, Table 5] Overview of the 26 evaluated models (sizes in billions, release year, open-source flag): CodeGen 2/6/16B; INCODER 1.3/6.7B; PolyCoder 2.7B; SantaCoder 1.1B; CodeGen2 1/3/7/16B; StarCoder 15B; CodeT5+ 16B; CodeLlama 7/13/34B; WizardCoder-CodeLlama 34B; Phind-CodeLlama 34B; GPT-J 6B; GPT-Neo 2.7B; ChatGPT; GPT-4; Vicuna 7/13B; StableLM 7B; Mistral 7B.

## Ground-truth defects found (page-tagged)

- [p9] 18 defects (11% of problems) in the original HumanEval ground-truths: (i) unhandled edge-case ×5; (ii) bad logic ×10 (most serious — original "ground-truth" does not reflect user intent); (iii) performance issue ×3. Detected via differential testing between authors' re-implemented ground-truth and the original. Fig. 4: HumanEval #124 `valid_date` — Python `and`/`or` precedence bug labels 12-31-1999 invalid; exposed only by an auto-generated test input, not by any base test.

## Limitations stated by authors

- [p2, p10] Authors frame limitations of prior benchmarks (insufficient tests, imprecise specs), not of EvalPlus itself. Stated future work: apply EvalPlus to more benchmarks such as MBPP; integrate with formal verification (Dafny) or validation (translation validation) for stronger guarantees; use the generator to warn developers of flaws in accepted AI pair-programming code. [p6/p10] EvalPlus requires ground-truth solutions to cross-check LLM code (oracle dependency). HumanEval+-MINI effectiveness is validated only on the studied models (leave-one-out). NOTE: the paper has no explicit "Limitations" section and no human-subjects discussion — it is a benchmark/D&B paper.

## Verbatim key quotes (exact pages)

- [p2] "we argue that current programming benchmarks are inadequate for assessing the actual correctness of LLM-generated code, leading to false confidence in the results."
- [p2] "Current programming benchmarks often only include on average less than 10 tests for each coding problem."
- [p6] "by inspecting ground-truths in the original HUMANEVAL, we found over 10% of them are incorrectly implemented."
- [p1] "reducing the pass@k by up-to 19.3-28.9%."
- [p8] "using coverage and mutation analysis seems to be unnecessary in addition to using sample killings, they still serve as the base guarantees for the theoretical test adequacy."

## For this thesis

- Core methodological justification: EvalPlus proves that naive / small hand-written test suites systematically inflate pass rates and can even reverse model rankings — direct support for the thesis claim that a naive "tests pass = correct" oracle gives a false-confidence, miscalibrated correctness signal. Establishes WHY the thesis must validate test adequacy BEFORE freezing pre-validated recommendations, and why "tests pass" is a calibrated oracle only when the tests are strong.
- Test-adequacy validation step to borrow: before accepting a recommendation as "correct", run an augmented, corner-case-rich test suite; treat coverage + mutation-killing as cheap *theoretical* adequacy guarantees, and empirical counter-example ("sample killing") detection as the strongest adequacy criterion (p5, p8) — a template for the thesis's test-adequacy gate on the benchmark.
- Human-in-the-loop verification precedent: EvalPlus's human filtering is (a) hand-crafted input-contract assertions (83/164 tasks) to reject invalid inputs, and (b) manual re-implementation of the >10% wrong ground-truths (p4–p6). This is the precedent for the thesis's manual filtering of wrong reference items — a human verifies the oracle itself, not just the outputs.
- Oracle-correctness caveat to inherit: EvalPlus shows even canonical "ground-truth" answers can be wrong (11% in HumanEval, p9). The thesis's verification arm inherits this assumption — any "validated correct/incorrect" label must itself be cross-checked, since a wrong oracle silently mislabels the whole benchmark.
- Important scope correction: EvalPlus uses an LLM only to generate test INPUTS, with correctness decided by differential testing against a reference implementation — there is NO LLM-as-judge screening tests-vs-spec in this version. If the thesis cites it as "LLM-judged test screening", that is inaccurate for v3; the transferable idea is LLM-as-input-generator plus program contracts plus differential-testing oracle.
- Caveats: benchmark/D&B paper, no human subjects, no educational or learner context; its oracle presupposes an executable ground-truth reference, which the thesis's "pre-validated recommendation" label only partially provides; the 80× augmentation cost (ChatGPT seeds + 1-hour mutation budget/task) is heavier than a typical course-level benchmark.
