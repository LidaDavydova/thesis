# LLMSearchDecide

| Field | Value |
|---|---|
| Key | `LLMSearchDecide` |
| Authors | Sofia Eleni Spatharioti, David Rothschild, Daniel G. Goldstein, Jake M. Hofman |
| Venue | CHI 2025 (CrossRef, published 2025-04-25, pages 1-15) |
| Rank | CORE A* conference (CHI) |
| Citations | 113 (OpenAlex, 2026-12-23); CrossRef records 41 |
| Section | 2.2, 2.4 |
| Tier | 1 — read in full |

## Contribution

Two randomized online experiments (N=90, N=120) comparing an LLM-based search
interface against traditional search on a real decision task. LLM search is twice as
fast and users like it more, yet when the LLM quietly errs users **follow the error** —
93% correct choices with traditional search against 47% with the LLM on the one item
where the model was known to fail. Experiment 2 shows the fix: color-coding the answer
text by model token-confidence makes users re-query the unreliable parts and more than
doubles accuracy on the same item (26% → 58%), at a measurable cost in time and queries.
This is the closest measured cousin of the thesis RQs: it quantifies both the
overreliance failure and a confidence-triggered verification nudge with its effort bill.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Overreliance on an LLM answer plus an explicit confidence cue that prompts verification — the §2.2 failure mode and the §2.4 intervention construct in one paper (pp. 7-8, 10-11) |
| Verification-as-cost | 4 | Time and query counts reported per condition; highlighting slows decisions and adds ~1 query exactly where the model is unreliable — the cost side of prompting verification (pp. 6-7, App. C pp. 14-15) |
| Code/LLM context | 3 | Real GPT-3.5/GPT-3 pipeline and token probabilities, but consumer search, not code; the cited highlighting work is in code completion (pp. 3-4, 8) |
| Experimental method | 4 | Two preregistration-style randomized between-subjects experiments with mixed models and GLMs; MTurk samples modest (N=90/120) and task invented (pp. 4, 8) |
| Education relevance | 1 | Consumer decisions, no learners or pedagogy (p. 4) |

**17/20 — HIGH.** RQ link: for RQ1/RQ3 it is the empirical template — accuracy equal
when the model is right, collapses when it is wrong while perceived reliability stays
high (p. 8); for RQ2 it prices verification: the cue that works costs time and queries,
which is exactly the trade the pilot measures against the `none` and `static` arms.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | Exp 1: LLM-search vs traditional (Bing API), between-subjects (p. 4). Exp 2: three conditions on identical GPT-3 text — plain, high+low confidence highlighting (green >50%, red ≤50% token probability), low-confidence-only red (p. 8) |
| Participants | Exp 1 N=90 US MTurk (≥2500 HITs, 99% approval, Master's), $4; Exp 2 N=120 MTurk, $5; no demographics collected (pp. 4, 8) |
| Task | Choose an urban-delivery SUV by a stated metric (cargo volume / total length), known correct answer; 5 search tasks; a engineered hard item — 2020 Toyota 4Runner, where GPT-3.5 confuses seats-up/seats-down cargo volume and reports the largest as the smallest — placed last in both conditions (p. 4) |
| Cue manipulation | Exp 2 highlights answer tokens by model generation probability (GPT-3 used because GPT-3.5 exposes no logprobs); 50% threshold chosen by pilot; ≥3-color schemes tested and worse (p. 8) |
| Measures | Log-time LMM with worker random effects; Poisson GLMs for query count and complexity; accuracy per task; 7-point reliability and experience scales; free-text (pp. 4-5, 7) |
| Caveat kept by authors | Token probabilities are not calibrated to correctness, less so post-RLHF — the cue works as a *reliability signal to the human*, not a truth signal (p. 11) |

## Findings

| Finding | Value | Page |
|---|---|---|
| LLM search twice as fast | 3.4 min [2.8, 4.1] vs 1.6 min [1.4, 1.9]; condition −0.31613 log10-min, t(78)=−5.70 p<.001 | 4 |
| Fewer but more complex queries | count 2.5 vs 1.9 (p=0.02); complexity 1.8 vs 3.4 (p<.001) | 7 |
| Easy items: no accuracy difference | 92.3% vs 95.3%, z=0.99 p=0.33 | 7 |
| Hard item: overreliance | 93% traditional vs 47% LLM, condition −2.72, z=−3.46 p<.001 | 7 |
| Follow-the-error behavior | of 30 single-query LLM users, 23 wrong, following the LLM; ≥4-query users all correct; nobody re-queried after an error | 7-8 |
| Users unaware | perceived reliability n.s. between conditions, t(62.03)=0.11 p=0.91; experience favors LLM 4.41 vs 3.10, p<.001 | 8 |
| Confidence cue doubles hard-item accuracy | control 26% vs high+low 58%, t(74.47)=−2.98 p<0.01; low-only 53%, t(70.36)=−2.44 p=0.02 | 10 |
| Cue triggers targeted verification | meaningful follow-up queries after an unreliable answer 2 vs 15 (control vs treatments); follow-ups concentrate where the first answer was wrong | 10 |
| Cue costs effort | treatments slower overall (high+low t(113)=2.09 p=0.04); hard-task decision time up only in treatments (p=0.01, p<.001); hard-task queries 3.0/3.6 vs 2.2 (p=0.05, p=0.002) | 14-15 |
| Satisfaction untouched by cues | Exp 2 reliability 4.1/3.8/4.0, experience 4.2/3.9/3.7, all n.s. | 10-11 |

## Quotes

> "if we want to encourage people to think critically about the LLM results, we need to
> give them cues" (p. 11)

> "effective tools should not only deliver accurate information but also actively support
> users in questioning and verifying that information" (p. 11)

> "expressed concerns about the lack of sources or citations, making it difficult to
> verify the reliability of the information" (p. 8, on the low-reliability raters)

## Limitations

Authors' own (pp. 11-12): MTurk samples without demographics; one artificial decision
domain (SUV specs); the hard item is engineered by a pre-prompt that forces the model
error; highlighting relies on token probabilities that are not calibrated to answer
correctness (and degrade with RLHF), so the recipe may not transfer to newer models;
GPT-3 was used in Exp 2 only to obtain logprobs.

Not admitted, opening for the thesis: the cue is *model*-confidence, not
*user*-confidence — it gates verification on the system's uncertainty while the thesis
gates on the user's; the two can disagree (calibrated model, overconfident user —
precisely the `AsConfidenceAligns` type-B profile), which is a structural argument for
measuring both sides. Verification was measured only by query counts and time in a
search interface; there is no per-participant gating policy, no learning over trials,
and perceived reliability was too coarse (7 points, once) to test whether the cue moved
confidence itself.

## Takeaway

For §2.2: the sharpest recent demonstration that satisfaction and measured reliability
judgments do not track error exposure — users rate the system that misleads them as
reliable as the honest one, so "did the user trust appropriately" cannot be read from
attitudes, only from behavior on items where the model fails. For §2.4: confidence
surfaced *in the answer text* converts idle confidence into verification behavior and
pays for it in time and queries — direct support for an adaptive verification design,
and the baseline cost figure the pilot's effort analysis can be compared against. Its
gating signal is the model's, not the user's: the thesis sits exactly in the gap the
paper leaves open.

## Snowball

Backward: Vasconcelos, Bansal, Fourney, Liao, Vaughan TOCHI 2024 — uncertainty
highlighting in AI code completions (edit probability beat generation probability);
Tankelevitch et al. CHI 2024 — metacognitive demands of generative AI (§2.5); Liu,
Zhang, Liang 2023 arXiv:2304.09848 — verifiability in generative search engines (pairs
with `Fok2023Verifiability`); Passi & Vorvoreanu 2022 — overreliance literature review;
Passi et al. 2024 — appropriate-reliance synthesis; Kim, Liao et al. FAccT 2024 —
verbalized LLM uncertainty and overreliance; Buçinca et al. CSCW 2021 (IN REPO);
Kadavath et al. 2022 arXiv:2207.05221 (model self-knowledge); Nourani et al. IUI 2021 —
anchoring; Yin et al. CHI 2019; Lu & Yin CHI 2021.
Forward: 113 OpenAlex citations to triage later.
