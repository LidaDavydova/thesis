# LLMSearchDecide — reading notes

Spatharioti, Rothschild, Goldstein, Hofman (Microsoft Research). «Effects of LLM-based
Search on Decision Making: Speed, Accuracy, and Overreliance». CHI '25, 15 pages,
DOI 10.1145/3706598.3714082. (p.1)

## p.1 Abstract
- Two online randomized experiments: LLM-based search vs traditional search.
- LLM condition: faster tasks, fewer but more complex queries, more satisfying experience.
- Decision accuracy comparable when the LLM was correct; **overreliance on incorrect
  information when the model erred**.
- Experiment 2: color-coded highlighting (confidence-based) helped users detect errors,
  improved decision accuracy **without affecting other outcomes**.
- Framing: «importance of effectively communicating uncertainty to mitigate overreliance».

## p.2 Related — productivity
- Noy & Zhang (writing), Brynjolfsson (customer service, gains for lower-skilled),
  Dell'Acqua et al. BCG consultants: gains on tasks where the LLM is strong, **accuracy
  drops on tasks where it performs poorly**; Peng et al.: Copilot developers completed
  tasks in less than half the time.
- Positioning: not writing/coding — everyday decision making; proposes and tests simple
  UI solutions to mitigate overreliance.

## p.3 Related — hallucination & uncertainty communication
- Kadavath: LLMs can be trained to assign confidence but **not always calibrated,
  especially in complex contexts**; Yin: uncertainty-signaling ability limited and
  context-dependent; Lin: train models to verbalize uncertainty.
- Vasconcelos et al. [49]: color-coded highlighting in programming; highlighting by
  **edit probability more effective than by generation probability (model confidence)**.
- Natural-language uncertainty («I'm not sure, but…») reduces overreliance, wording
  matters [21]; HILL, RELIC interactive alerting systems promising.
- This work adapts [49]'s highlighting to LLM search, at scale with hundreds of users.

## p.3 Domain and RQs
- Domain: online product research — buying an SUV for an urban delivery service;
  decision metric = cargo space / total length ratio (well-defined correct answer).
- Traditional search behavior: one-product-one-dimension queries; LLM allows one complex
  head-to-head query («Which vehicle has a larger cargo space to length ratio…»).
- RQ1 efficiency (time, number/complexity of queries); RQ2 accuracy; RQ3 perceptions
  (experience, perceived reliability); RQ4 confidence and errors — compensation for LLM
  mistakes with/without cues indicating model confidence.

## p.4 Experiment 1 design
- 5 tasks per participant, random SUV pair each; choose best for deliveries.
- Between-subjects 2 conditions: «experimental search engine» (Bing API, links+snippets)
  vs «experimental AI-generated search tool» (GPT-3.5, natural language,
  non-conversational on purpose — isolates response nature from interaction mode).
- Spring 2023; GPT-3.5 was the best API-available model (footnote 1).
- Determinism: temperature 0, frequency/presence penalty 0.
- Limits: 10 searches per task, 1000 characters per search; ≥1 search before deciding;
  full search history always revisitable.
- **Challenging task by construction**: task 5 identical for everyone, 2020 Toyota
  4Runner — GPT-3.5 tends to confuse cargo space seats-up vs seats-down and reports the
  largest-cargo SUV as smallest; same item last position in BOTH conditions (easy tasks
  1-4 = model-correct domain).
- N=90 US MTurk (≥2500 HITs, 99% approval, Masters), $4, no demographics collected.

## p.4 Experiment 1 results — efficiency
- LMM: log10(task_duration_full) ~ (1|worker_id) + as.factor(task_num) + condition.
- Condition effect: Estimate −0.31613, SE 0.05542, t(78) = −5.70, p<.001.
- Back-transformed averages: traditional 3.4 min (95% CI [2.8, 4.1]) vs
  LLM 1.6 min (95% CI [1.4, 1.9]) — roughly 50% reduction; also lower variance;
  effect visible from the first round; learning effect across tasks in both conditions.

## Pages 5-8 (read 2026-12-23)

p.5: Fig.1 interface screenshots (scenario/metric instructions left, search tool right, notepad bottom-left).

p.6: Fig.2 efficiency+complexity panels (time, queries, complexity by condition and task; per-participant points, o=correct, x=incorrect).

p.7 QUERIES: glmer Poisson num_queries ~ (1|worker_id)+task_num+condition; condition Estimate −0.26 SE 0.12 z=−2.244 p=0.02; estimated avg queries 2.5 [2.1,3.0] traditional vs 1.9 [1.7,2.2] LLM. Most LLM users issue 1 query/task; traditional mode 2. COMPLEXITY (1-5 scale = count of unique elements: products/dimensions/math): glmer Poisson; condition Estimate 0.65 SE 0.09 z=7.38 p<.001; avg complexity 1.8 [1.6,2.1] traditional vs 3.4 [3.1,3.8] LLM; LLM queries mostly complexity 2 or 5; traditional lots of complexity-1 queries that almost always end correct despite cost in time/queries.

p.7-8 ACCURACY: easy tasks 1-4 GLM logistic: condition n.s. (z=0.99, p=0.33); correct-decision prob 92.3% [83,97] traditional vs 95.3% [89,98] LLM. Hard task 5 (LLM-erring): condition Estimate −2.72 SE 0.79 z=−3.46 p<.001; 93% (SE 5% [76,98]) traditional vs 47% (SE 7% [34,61]) LLM. Behavioral breakdown (n=51 LLM): 30 issued ONE query → 23 got wrong answer from LLM and chose wrong, 7 got right and chose right; 10 issued exactly two queries → 6 right/4 wrong, outcome directly tracked LLM accuracy; 11 issued ≥4 queries → ALL got accurate responses (query specificity mattered) and ALL chose correctly. NO participant re-query'd or refined after an incorrect response (p.8). Pasted-the-question queries failed; rewritten queries succeeded.

p.8 PERCEPTIONS: reliability Likert 5pt — no difference t(62.03)=0.11 p=0.91, both high (4-5) despite LLM users seeing errors → users unaware of errors. Experience: LLM 4.41 vs traditional 3.10, t(58.00)=8.38 p<.001 (LLM strongly preferred). Free-text: valued precision/speed/simplicity; low-reliability raters cited lack of sources/citations making verification difficult (direct support for evidence-panel rationale).

p.8 EXPERIMENT 2 design: 3 conditions between-subjects, SAME LLM text (GPT-3, zero temperature — chosen for token-probability access; GPT-3.5 has none in Exp1); only visual display of numeric measurements varies: control = plain text; «High + low confidence» = green >50% token prob + red ≤50%; «Low confidence only» = red only. Highlighting threshold 50% generation probability; footnote: ≥3-color schemes piloted, less effective than 1-2 colors. 3 decision tasks, same cargo/length metric; task 3 «challenging»: LLM likely wrong AND LOW confidence (engineered by pre-prompting GPT-3 with ground truth except first query of task 3).

## Pages 9-12 (read 2026-12-23, lines 147-246)

- p.9: Exp2 continued: N=120 US MTurk vetted high-effort pool, ≥2500 HITs 99% approval, $5, no demographics. Task 3 first query often contains mistakes highlighted low-confidence; key question: do treatments issue double-check follow-up queries.
- p.9: Exp2 accuracy on hard task 3: control 26%; high+low highlighting 58% (t(74.47)=−2.98 p<0.01); low-confidence-only 53% (t(70.36)=−2.44 p=0.02) — "more than doubled accuracy". Easy tasks 1-2: comparable across all three conditions, quite high.
- p.10: follow-up query mechanism: control — 19 participants made complex first queries in tasks 2-3, only 2 meaningful follow-ups (all correct t2, all wrong t3); treatments — similar first queries rose 24 (t2) → 31 (t3), meaningful follow-ups 5 → 15; follow-up rate slightly higher than control when already correct, MUCH higher when initial answer wrong → cue-triggered verification is targeted, not blanket.
- p.10: perceptions Exp2: reliability 4.1 (no highlight) / 3.8 (low only) / 4.0 (high+low), no significant differences (p=.19, p=.06); experience 4.2 / 3.9 / 3.7, ns. Free-text: confidence-indicator users MORE likely to voice lack-of-sources concerns — cues drew attention to reliability questions.
- p.10-11: Discussion restates: ~half time, fewer+mored complex queries, overreliance (60% single query on hard task), unawareness of errors (identical reliability ratings); highlighting works; design message: "if we want to encourage people to think critically … we need to give them cues … even very simply cues such as coarse-grained highlighting of potentially unreliable information can help" + principle "effective tools should not only deliver accurate information but also actively support users in questioning and verifying that information" (p.11).
- p.11: token probabilities not necessarily calibrated wrt correctness, worse after RLHF [37]; had to use GPT-3 (no token probs in 3.5+). Unanticipated strength of traditional search: comparison pages gave correct answers in <4 queries; limits: single domain, simplified task, non-conversational GPT, no RAG citations available at experiment time (footnote 5 p.11); future: other uncertainty channels (qualifying statements, numeric scores, hyperlinks); demographic tailoring open question (education attainment!).
- p.12: incentive discussion (couldn't rule out low effort; randomization defends; incentives can backfire [14,44]); conclusion: efficiency+satisfaction up, overreliance a growing concern, communicating uncertainty = key HCI challenge.
- p.12+ refs start: [8] Buçinca et al. 2021 CSCW cognitive forcing (IN REPO); [11] Dell'Acqua et al. 2023 HBS WP jagged frontier; [19] Kadavath et al. 2022 arXiv 2207.05221 "LMs (mostly) know what they know"; [21] Kim, Liao, Vorvoreanu, Ballard, Vaughan 2024 FAccT "I'm Not Sure, But..." NL uncertainty → reliance & trust; [23] HILL hallucination identifier CHI 2024; [9] RELIC self-consistency CHI 2024; [25] Lin et al. 2022 TMLR verbalized uncertainty; [24] Lewis et al. 2020 RAG NeurIPS.

## Pages 13-15 (read 2026-12-23, lines 247-324, end of file)

- p.13 refs (snowball candidates): [49] Vasconcelos, Bansal, Fourney, Liao, Vaughan TOCHI 2024 «Generation probabilities are not enough: … uncertainty highlighting in AI-powered code completions» — CODE context, check repo (Bansal already in); [47] Tankelevitch et al. CHI 2024 «The metacognitive demands and opportunities of generative AI» — §2.5 neighbor, check; [30] Liu, Zhang, Liang 2023 arXiv 2304.09848 «Evaluating verifiability in generative search engines» — pairs with Fok2023Verifiability; [39] Passi & Vorvoreanu 2022 MSR tech report «Overreliance on AI: Literature Review»; [38] Passi et al. 2024 MSR synthesis «Appropriate reliance on Generative AI»; [34] Nourani et al. IUI'21 anchoring bias in XAI; [50] Yin, Vaughan, Wallach CHI 2019 accuracy→trust; [31] Lu & Yin CHI 2021 reliance when feedback limited; [41] Peng et al. Copilot arXiv 2302.06590; [43] Sellen & Horvitz CACM 2024 AI co-pilot aviation.
- p.14 App B: tutorials both conditions; Table 1 real Bing logs 2022 SUV queries: 63% mention 1 vehicle 0 dimensions, only ~0.4% multi-vehicle multi-dimension — justifies engineered complex queries; speed-accuracy joint plot: LLM users upper-left (less time variance, more accuracy variance from the hard item).
- p.14-15 App C (Exp2 efficiency — verification COST numbers for RQ2): learning effect 3.3 min [2.9,3.7] task1 → 1.8 min [1.6,2.0] task2 across conditions; treatments slightly slower overall — high+low vs control t(113)=2.09 p=0.04, low-only ns (t=0.63 p=0.53); on the unreliable task 3 decision time increases ONLY in treatments (low-only t(72.79)=−2.53 p=0.01; high+low t(72.63)=−3.70 p<0.001); queries easy tasks 2.3/2.7/2.7 (control/low/high+low) no sig diff; task 3: 3.0 vs 2.2 (t(70.97)=−2.00 p=0.05) and 3.6 vs 2.2 (t(73.21)=−3.29 p=0.002) — cue-driven verification costs ~1 extra query and measurable time, buys 26%→53-58% accuracy.
- Paper fully read (15/15 pages noted). Ready to write summary.
