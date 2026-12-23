# Verification log

Every load-bearing claim in `insights/` (each number, each quote, each "X shows Y") gets one
row before it reaches the thesis, and so does every number `scripts/check_numbers.py` flags
in a summary. Check deterministically first: grep the converted text, resolve the DOI.

| # | Claim | Key | Check | Result | Where | Action |
|---|-------|-----|-------|--------|-------|--------|
| V1 | Bib entry authors/title/year match the record | LeeSee2004 | CrossRef DOI 10.1518/hfes.46.1.50_30392 | match | CrossRef | none |
| V2 | Bib entry authors/title/year match the record | KrugerDunning1999 | CrossRef DOI 10.1037/0022-3514.77.6.1121 | match | CrossRef | none |
| V3 | Bib entry authors/title/year match the record | PoursabziSangdeh2021 | CrossRef DOI 10.1145/3411764.3445315 | match | CrossRef | none |
| V4 | Bib entry authors/title/year match the record | Schemmer2023Appropriate | CrossRef DOI 10.1145/3581641.3584066 | match | CrossRef | none |
| V5 | Bib entry authors/title/year match the record | Bo2025 | CrossRef DOI 10.1145/3706598.3714097 | match | CrossRef | none |
| V6 | Bib entry authors/title/year match the record | Chen2023 | CrossRef DOI 10.1145/3610219 | match | CrossRef | none |
| V7 | Bib entry authors/title/year match the record | Bansal2021 | CrossRef DOI 10.1145/3411764.3445717 | match | CrossRef | none |
| V8 | Bib entry authors/title/year match the record | Wang2019 | CrossRef DOI 10.1145/3290605.3300831 | match | CrossRef | none |
| V9 | Bib entry authors/title/year match the record | Kocielnik2019 | CrossRef DOI 10.1145/3290605.3300641 | match | CrossRef | none |
| V10 | Bib entry authors/title/year match the record | Bucinca2021 | CrossRef DOI 10.1145/3449287 | match | CrossRef | none |
| V11 | Published version is IMWUT 7 (CSCW1) Article 129, April 2023; bib year was 2022 | Vasconcelos2022 | CrossRef DOI 10.1145/3579605 + PDF header p. 1 (`lit/converted/Vasconcelos2022.md`) | mismatch → corrected | CrossRef + PDF p. 1 | year set to 2023, number/articleno added in `references.bib`; citation key still reads `Vasconcelos2022` — rename awaits Lidia's approval |
| V12 | Bib entry authors/title/year match the record | Schemmer2022 | CrossRef DOI 10.1145/3514094.3534128 | match | CrossRef | none |
| V13 | Bib entry authors/title/year match the record | SrinivasanAdjustForTrust | CrossRef DOI 10.1145/3742413.3789136 | match | CrossRef | none |
| V14 | Bib entry authors/title/year match the record | Zhang2024Verify | CrossRef DOI 10.1145/3670653.3670660 | match | CrossRef | none |
| V15 | Bib entry authors/title/year match the record | CascadedLM2025 | CrossRef DOI 10.52202/085713-0388 | match | CrossRef | none |
| V16 | Bib entry authors/title/year match the record | Liu2023EvalPlus | CrossRef DOI 10.52202/075280-0943 | match | CrossRef | PDF fetched from arXiv 2305.01210 v3 |
| V17 | Bib entry authors/title/year match the record | Ciancarini2027 | CrossRef DOI 10.1016/j.jlamp.2026.101192 | match | CrossRef | year 2027 confirmed: JLAMP assigns the article to the 2027 issue |
| V18 | Bib entry authors/title/year match the record | Cambaz2024 | CrossRef DOI 10.1145/3626252.3630958 | match | CrossRef | none |
| V19 | Bib entry authors/title/year match the record | Denny2024 | CrossRef DOI 10.1145/3624720 | match | CrossRef | none |
| V20 | Bib entry authors/title/year match the record | Ma2024 | CrossRef DOI 10.1007/978-3-031-64302-6_19 | match | CrossRef | none |
| V21 | Entry was malformed (volume `{115 2}`, pages `502-17`, no DOI); correct record is Psychological Review 115(2) 502-517 | MooreHealy2008 | CrossRef DOI 10.1037/0033-295X.115.2.502 | mismatch → corrected | CrossRef | entry rewritten in `references.bib` with DOI |
| V22 | Bib entry authors/title/year match the record | YanivKleinberger2000 | CrossRef DOI 10.1006/obhd.2000.2909 | match | CrossRef | none |
| V23 | Verification-cost parity makes people skip verification (quote, p. 3) | Vasconcelos2022 | grep of converted text under `<!-- page 3 -->` in `lit/converted/Vasconcelos2022.md` | match | converted p. 3 | none |
| V24 | "As the effort to understand the explanation decreases, overreliance decreases" (Prediction 2, p. 7); H2a supported, harder explanation -> more overreliance (p. 18) | Vasconcelos2022 | grep under page markers 7 and 18 | match | converted pp. 7, 18 | none |
| V25 | Explanations help only where the user can already verify; effect disappears on the hardest decisions (pp. 7-8) | Zhang2024Verify | grep under page markers 7 and 8 | match | converted pp. 7, 8 | none |
| V26 | Example-based explanations reach complementary performance (p. 14) and were chosen to require non-trivial reasoning (p. 8) | Chen2023 | grep under page markers 14 and 8 | match | converted pp. 8, 14 | none |
| V27 | `check_numbers.py` flagged `2.4 cited p. 2` in `summaries/Zhang2024Verify.notes.md` | Zhang2024Verify | re-read line | false positive | notes line "Useful for §2.4" | none — section label `§2.4` parsed as a number, not a claim |
| V23 | Bib entry authors/title/year match the record | Baayen2008 | CrossRef DOI 10.1016/j.jml.2007.12.005 | match | CrossRef | none |
| V24 | Bib entry authors/title/year match the record | Piaggio2006 | CrossRef DOI 10.1001/jama.295.10.1152 | match | CrossRef | none |
| V25 | Bib entry authors/title/year match the record | Lakens2017 | CrossRef DOI 10.1177/1948550617697177 | match | CrossRef | none |
| V26 | Bib entry authors/title/year match the record | Kazemitabaar2023 | CrossRef DOI 10.1145/3544548.3580919 | match | CrossRef | none |
| V27 | Bib entry authors/title/year match the record | Prather2024 | CrossRef DOI 10.1145/3632620.3671116 | match | CrossRef | none |
| V28 | Bib entry authors/title/year match the record | Suresh2021 | CrossRef DOI 10.1145/3465416.3483305 | match | CrossRef | none |
| V29 | MBPP task set comes from this paper | Austin2021MBPP | arXiv abs page 2108.07732 | match | arXiv | no DOI (arXiv-only); cited in ch3 |
| V30 | Bib entry authors/title/year match the record | He2023Knowing | CrossRef DOI 10.1145/3544548.3581025 | match | CrossRef | none — CrossRef cites 110, OpenAlex 247; summary header names both |
| V31 | Bib entry authors/title/year match the record | AsConfidenceAligns | CrossRef DOI 10.1145/3706598.3713336 | match | CrossRef | none — published version cited, arXiv 2501.12868 kept in eprint |
| V32 | bib: LLMSearchDecide vs CrossRef 10.1145/3706598.3714082 | match (title, 4 authors, CHI 2025 proceedings, ACM, pp. 1-15) | references.bib | keep |
| V33 | WhoValidates | references.bib | CrossRef DOI 10.1145/3654777.3676450 — UIST 2024 proceedings-article,  Shankar/Zamfirescu-Pereira/Hartmann/Parameswaran/Arawjo, 2024-10-11, pages 1-14 — matches summary and status.md; arXiv 2404.12272 verified 2024-04-18 (export.arxiv.org), kept as read-version note | match | 2026-12-23 | — |

## Conversion provenance

All 22 PDFs in `lit/pdfs/` have been converted to `lit/converted/<key>.md` with
`<!-- page N -->` markers by `scripts/convert_pdf.py` (per-page anydoc). Eight pages that
anydoc falsely rejected as ImageBased (they carry a text layer) were filled in-place with
`pdftotext -layout`: PoursabziSangdeh2021 p. 9, Cambaz2024 p. 1, Bo2025 pp. 18-21,
Chen2023 pp. 30-31. Page numbers
in those passages are exact; reading order inside a page may differ from the visual column
order — quote from neighbouring converted pages, not from patched ones, where possible.

2026-12-11: Lidia added Bansal2021 (16 pp.), Ciancarini2027 (13 pp.) and MooreHealy2008
(16 pp., APA version); all three converted clean from their text layer, no patches.

## Summary claims

| # | Claim | Key | Check | Result | Where | Action |
|---|-------|-----|-------|--------|-------|--------|
| S1 | Bansal2021 full summary (all numbers, quotes, page cites) | Bansal2021 | check_numbers.py vs converted (24 numbers) | 1 mismatch, fixed | summaries/Bansal2021.md | "22% self-reported using confidence" moved p. 12 → p. 11 (Table 3 is on p. 11); rerun 2026-12-11 clean: 24 checked, 0 to fix |
| S2 | MooreHealy2008 full summary (all numbers, quotes, page cites) | MooreHealy2008 | check_numbers.py vs converted (26 numbers) | match, rerun 0 to fix | summaries/MooreHealy2008.md | none |
| S3 | Ciancarini2027 full summary (all numbers, quotes, page cites) | Ciancarini2027 | check_numbers.py vs converted (5 numbers) | 1 wrong-page (section number 2.6 mistaken for page claim), rephrased; rerun 5 checked 0 to fix | summaries/Ciancarini2027.md | verification-burden sentence confirmed on p. 9 (converter page markers) |
| S4 | LeeSee2004 full summary (all numbers, quotes, page cites) | LeeSee2004 | check_numbers.py vs converted (2 numbers after rewording) | match, rerun 0 to fix | summaries/LeeSee2004.md | pass 1 flagged section tokens '2.2' on two lines — reworded per S3 lesson |
| S5 | KrugerDunning1999 full summary (all numbers, quotes, page cites) | KrugerDunning1999 | check_numbers.py vs converted | match, 9 numbers 0 to fix | summaries/KrugerDunning1999.md | none |
| S6 | Chen2023 full summary (all numbers, quotes, page cites) | Chen2023 | check_numbers.py vs converted | match, 12 numbers 0 to fix | summaries/Chen2023.md | none |
| S7 | Schemmer2023Appropriate full summary (all numbers, quotes, page cites) | Schemmer2023Appropriate | check_numbers.py vs converted | 2 mismatches fixed, rerun 8 numbers 0 to fix | summaries/Schemmer2023Appropriate.md | down-sampling fact moved to p. 9; significance phrased in words (ACM italic obfuscation) |
| S8 | PoursabziSangdeh2021 full summary (all numbers, quotes, page cites) | PoursabziSangdeh2021 | check_numbers.py vs converted | 3 flags fixed (section token; r2 page; multi-page N list form), rerun 4 numbers 0 to fix | summaries/PoursabziSangdeh2021.md | statistics deliberately cited in words — ACM italics obfuscate digits |
| S9 | Bo2025 full summary (all numbers, quotes, page cites) | Bo2025 | check_numbers.py vs converted | match, 6 numbers 0 to fix | summaries/Bo2025.md | significance levels cited in words; Appendix E stats (pp. 18-19 patched region) not cited numerically |
| S10 | Bucinca2021 full summary (all numbers, quotes, page cites) | Bucinca2021 | check_numbers.py vs converted | 1 fix (demographics p. 8 → p. 9), rerun 3 numbers 0 to fix | summaries/Bucinca2021.md | F/p statistics obfuscated by ACM italics — significance cited in words |
| S11 | Kocielnik2019 full summary (all numbers, quotes, page cites) | Kocielnik2019 | check_numbers.py vs converted | match, 4 numbers 0 to fix | summaries/Kocielnik2019.md | statistics cited sparingly; M-values verified on pp. 8-11 before writing |
| S12 | Wang2019 full summary (all numbers, quotes, page cites) | Wang2019 | check_numbers.py vs converted | match, 0 numeric page-cites (qualitative paper) | summaries/Wang2019.md | authors taken verbatim from references.bib entry, not from memory |
| S13 | Schemmer2022 full summary (all numbers, quotes, page cites) | Schemmer2022 | check_numbers.py vs converted | 1 fix (subgroup-sample sentence: 4,702 stated on p. 4, analysis on p. 6 → split cites), rerun 23 numbers 0 to fix | summaries/Schemmer2022.md | venue is AIES '22 per paper header (earlier queue note said IUI — wrong); abstract-only figures (automation-bias shares) excluded as not present in converted text |
| S14 | Vasconcelos2022 full summary (all numbers, quotes, page cites) | Vasconcelos2022 | check_numbers.py vs converted | 2 fixes: '95%' cited on wrong pages → replaced with words 'Bayesian credible intervals (pp. 20-27)'; header authors corrected to bib/CrossRef names (Vasconcelos/Jörke/Grunde-McLaughlin/Gerstenberg/Bernstein/Krishna) — converted first-page header shows alien names, artifact; rerun 1 number 0 to fix | summaries/Vasconcelos2022.md | pre-registration osf ids kept here not in summary (URL digits misflagged): S1 osf.io/a8kqu, S2 osf.io/3h8zj, S4 osf.io/hgz2x, S5 truncated in conversion; title variant: PDF header 'Explanations Reduce Overreliance ... Cost-Benefit Framework' vs bib/CrossRef 'Explanations Can Reduce Overreliance on AI Systems During Decision-Making' — re-check CrossRef title before thesis merge; key rename 2022→2023 pending Lidia |
| S15 | Zhang2024Verify full summary (all numbers, quotes, page cites) | Zhang2024Verify | check_numbers.py vs converted | 2 pre-emptive fixes (37-excluded total not on p. 5 → explicit 34+3; 0.66 cite moved to p. 5), 3 numbers 0 to fix | summaries/Zhang2024Verify.md | OR/CI statistics obfuscated by ACM italics — significance cited in words |
| S16 | SrinivasanAdjustForTrust full summary (all numbers, quotes, page cites) | SrinivasanAdjustForTrust | check_numbers.py vs converted | 1 fix (71%/64% accuracy cite p. 4 → p. 5), rerun 10 numbers 0 to fix | summaries/SrinivasanAdjustForTrust.md | §5 correlations and F1 obfuscated by ACM italics — cited in words |
| S17 | CascadedLM2025 full summary (all numbers, quotes, page cites) | CascadedLM2025 | check_numbers.py vs converted | match, 2 numbers 0 to fix | summaries/CascadedLM2025.md | notes via subagent; numbers deliberately sparse (Tables 1-7 partially scrambled in conversion — only legible cells trusted) |
| S18 | Liu2023EvalPlus full summary (all numbers, quotes, page cites) | Liu2023EvalPlus | check_numbers.py vs converted | 1 fix (venue 'pp. 21558-21572' misparsed as page-cite range → 'pages'), rerun 34 numbers 0 to fix | summaries/Liu2023EvalPlus.md | notes via subagent; paper's own 764.1/774.8 inconsistency handled by citing 764.1 (p. 6) only; scrambled table cells excluded |
| S19 | Denny2024 full summary (all numbers, quotes, page cites) | Denny2024 | check_numbers.py vs converted | match, 4 numbers 0 to fix | summaries/Denny2024.md | notes via subagent; numbers deliberately sparse — secondary-sourced figures kept in words with primaries named (Finnie-Ansley, Sarsa, Perry); venue corrected CACM 67(2) viewpoint, not ITiCSE |
| S20 | Cambaz2024 full summary (all numbers, quotes, page cites) | Cambaz2024 | check_numbers.py vs converted | match, 0 numeric page-cites (counts kept in words) | summaries/Cambaz2024.md | bachelor-thesis-derived SLR — cited as secondary synthesis; load-bearing numbers belong to primaries (Prather, Kazemitabaar2023, Sarsa, Finnie-Ansley) |
| S21 | Ma2024 full summary (all numbers, quotes, page cites) | Ma2024 | check_numbers.py vs converted | match, 4 numbers 0 to fix | summaries/Ma2024.md | exact p-values obfuscated by Springer italics — significance cited in words; headline percentages deliberately not repeated |
| S22 | Suresh2021 full summary (all numbers, quotes, page cites) | Suresh2021 | check_numbers.py vs converted | match, 1 number 0 to fix | summaries/Suresh2021.md | framework paper — taxonomy sentences only are citable; all figures inherited from cited examples |
| S23 | Section 2.2 insight (all claims, quotes, page cites) | 17 keys | check_insight.py | pass, 0 to fix, 12 of 18 claims paged | insights/2.2-overreliance.md | every page cite inherited from a checker-clean summary; draft paragraph is synthesis output, not thesis text |
| S24 | Section 2.3 insight (all claims, quotes, page cites) | 8 keys | check_insight.py | pass, 0 to fix, 16 of 22 claims paged | insights/2.3-explanations.md | no numeric claims; all quotes verbatim from phase-3 verified summary quote rows |
| S25 | Section 2.4 insight (all claims, quotes, page cites) | 7 keys | check_insight.py | pass, 0 to fix, 17 of 21 claims paged | insights/2.4-confidence.md | numbers re-verified against summaries (73.1% p. 9 and easy −0.22/hard +0.79 p. 8 MooreHealy; 12th→58th percentile p. 3 KrugerDunning); an unverified memory-of-r=.53 was caught and removed pre-check |
| S26 | Section 2.6 insight (all claims, quotes, page cites) | 15 keys | check_insight.py | pass, 0 to fix, 20 of 25 claims paged | insights/2.6-adaptive-verification.md | niche statement; 38%/20% spot-checked on Srinivasan p. 1 converted, 2% on Bansal p. 12, "over 10%" on Liu p. 6 |
| S27 | Full-set re-check 2026-12-13: all 22 summaries | all 22 keys | check_numbers.py (0 to fix) + scripted quote grep vs converted | pass with 5 quote fixes | summaries/ | quote misses that were converter artifacts (hyphenation, `*`, two-column jumble, `Na¨ıve`) kept as-is; see S28-S32 for real ones |
| S33 | Independent-LLM verification round, 2026-12-13: claims, number sense, page cites, design descriptions in all 22 summaries | all 22 keys | 4 fresh reviewer sessions (groups of 5-7 keys), each read summary + converted paper | 46 issues found, 46 fixed; re-check after fixes: 0 to fix | summaries/ | group verdicts: clean - Schemmer2023Appropriate; issues fixed - Bansal2021×2, Bo2025×3, Chen2023×1, Ciancarini2027×3, LeeSee2004×2, Bucinca2021×6, KrugerDunning1999×1, MooreHealy2008×2, PoursabziSangdeh2021×2, Wang2019×4, Schemmer2022×5, SrinivasanAdjustForTrust×3, Zhang2024Verify×1, CascadedLM2025×3, Cambaz2024×1, Denny2024×3, Ma2024×1, Kocielnik2019×2, Liu2023EvalPlus×3, Suresh2021×1, Vasconcelos2022×7 |
| S34 | Bucinca2021 second author "Melissa Mazmalan" | Bucinca2021 | converted p. 1 byline + V10 CrossRef record | mismatch → corrected | summaries/Bucinca2021.md | invented author name; paper: Maja Barbara Malaya (Lodz University of Technology); references.bib was already correct |
| S35 | Vasconcelos2022 "N=350 (S1), 350 (S2)" and "left-hand-wall AI", "attention checks" | Vasconcelos2022 | grep of converted: "350" absent; "left-hand" absent; "attention" absent | mismatch → corrected | summaries/Vasconcelos2022.md | paper: S1 N=340 (p. 14), S2 N=340 (p. 17); simulated AI with 80% fixed accuracy (p. 9); Prolific screening, no attention checks (p. 12); result pages moved to 14-15/17-18; flat $4 pay S1-S3 (p. 12) |
| S36 | 8 remaining scripted-quote grep misses after fixes | Bo2025×2, CascadedLM2025, Ciancarini2027×2, Schemmer2023Appropriate×2, SrinivasanAdjustForTrust | targeted grep of distinctive fragments | verbatim in source — kept | converted/ | misses caused by the converter joining words around stripped `*`/page headers, combining diaeresis (Na¨ıve), and two-column interleave; each fragment confirmed present on its page |
| S28 | LeeSee2004 quote "Design for appropriate trust, not for greater trust." (p. 25) | LeeSee2004 | grep of converted text under `<!-- page 25 -->` | mismatch → corrected | summaries/LeeSee2004.md | paper reads "not greater trust"; removed inserted "for" inside the quotation marks |
| S29 | Ma2024 quote "LLM-generated bugs are not seen as problems but as features." (pp. 11-12) | Ma2024 | grep of converted pp. 11-12 (sentence spans a page break) | mismatch → corrected | summaries/Ma2024.md | paper reads "not seen as problems / but rather as features"; restored "rather", marked the page-break elision with "..." |
| S30 | Schemmer2022 quote "may be interpreted as a form of manipulating people to blindly accept AI advice" (p. 9) | Schemmer2022 | grep of converted text under `<!-- page 9 -->` | mismatch → corrected | summaries/Schemmer2022.md | paraphrase inside quotes; paper reads "can be understood as a form of manipulating people to blindly accept AI advice" — now verbatim |
| S31 | Srinivasan quote "Extreme levels of trust can act as a cognitive bias, leading to inappropriate reliance on the AI" (p. 7) | SrinivasanAdjustForTrust | grep of converted p. 6 | mismatch → corrected | summaries/SrinivasanAdjustForTrust.md | paraphrase inside quotes and wrong page; now verbatim "extreme values of user trust act as a cognitive bias for users in subsequent human-AI interactions, resulting in higher inappropriate reliance" (p. 6) |
| S32 | Srinivasan quote "It remains to be seen if all inappropriate reliance is equally bad." (p. 12) | SrinivasanAdjustForTrust | grep of converted p. 12 | mismatch → corrected | summaries/SrinivasanAdjustForTrust.md | paper's wording is the section-heading question "Is all inappropriate reliance equally bad?" — quoted verbatim |

| S37 | He2023Knowing full summary (all numbers, quotes, page cites) | He2023Knowing | check_numbers.py vs converted + quote grep after dehyphenation | 42 numbers 0 to fix; 3/3 quotes verbatim | summaries/He2023Knowing.md | none |
| S38 | AsConfidenceAligns full summary (all numbers, quotes, page cites) | AsConfidenceAligns | check_numbers.py vs converted + quote grep after dehyphenation | 33 numbers 0 to fix; 3/3 quotes verbatim | summaries/AsConfidenceAligns.md | none; "~75%" rounding replaced by raw counts, task curation numbers recited to p.6 |
| S39 | LLMSearchDecide summary: 57 numbers, 1 flag | kept with reason: "§2.4" in relevance table is a thesis section number, not a paper value; wrong quote (paraphrase) replaced by verbatim p. 8 quote | summaries/LLMSearchDecide.md | done |
| S40 | WhoValidates | summary check | check_numbers: 18 numbers, 3 to fix — all three are thesis section numbers (§2.4 twice, §2.7 once) misread as paper values, kept with reason per S39 precedent; quotes 4/4 verbatim via marker-stripped dehyphenation (converter hyphen-space splits handled), P7 quote uses the paper's curly apostrophes, alignment-scores quote page corrected to p.9 | 2026-12-23 | — | — |

## Insight claims

Four synthesis files exist (2.2, 2.3, 2.4, 2.6, logged as batch rows S23-S26; every page
cite inside them was inherited from a checker-clean summary). No insight claim has reached
the thesis text yet. Each Chapter 2 claim that is merged into `thesis-v2/chapter2.tex`
must get its own row here first, naming the insight file and section that carries it.
The draft paragraphs at the end of each insight file are the merge candidates; the
`work/` drafts remain Lidia's to rewrite.
| V34 | CFFPartialInfo | references.bib | CrossRef DOI 10.1145/3710946 — de Jong/Paananen/Tag/van Berkel, PACM HCI 9(2) 2025, pp. 1-30, Article CSCW048, published 2025-05-02 — matches summary header; OpenAlex cited_by_count 84 recorded | match | 2026-12-23 | — | — |
| S41 | CFFPartialInfo | summary check | check_numbers: 37 numbers 0 to fix (one «15%/45%» citation fixed to p.19 first); 4/4 quotes verbatim via dehyphenation (curly apostrophes normalised); page bisect in ad-hoc checker biased +1, pages re-confirmed against PDF running headers (abstract/§3.2 probes) | 2026-12-23 | — | — |
| V35 | ApproRelianceReview | references.bib | CrossRef DOI 10.1145/3772318.3791467 — Raees/Khan/Lykourentzou/Papangelis, CHI 2026 proceedings, pp. 1-24, published 2026-04-13 — matches summary header; OpenAlex cited_by_count 37 | match | 2026-12-23 | — | — |
| S42 | ApproRelianceReview | summary check | check_numbers: 21 numbers, 1 flag — «2.6» is thesis section ref §2.3/§2.6, kept with reason per S39/S40; venue percentages corrected to §3.3 p.4 verbatim (PACM HCI 30%/IUI 25%/CHI 23%) after notes inaccuracy; κ=0.80 page corrected p.3→p.4; quotes 5/5 verbatim via extended dehyphenation (hyphen+space splits) | 2026-12-23 | — | — |
| V36 | CrossRef 10.1007/s00146-025-02422-7 = Romeo & Conti, AI & SOCIETY 41(1) 259-278, online 2025-07-03 (issue year 2026) | AutomationBiasReview | CrossRef + OpenAlex | match | counts recorded as reported (OpenAlex 599, CrossRef 289, 2026-12-23) — implausibly high for a mid-2025 review, flagged not editorialised |
| S43 | AutomationBiasReview summary check: 32 numbers 0 to fix; quotes 7/7 verbatim (dehyphenation incl. hyphen+space; quote (5) matches only when quote-side dehyphenated — source «decision- making», thesis keeps «decision-making»; quote (7) has capital «Explanations» in source, cited p.15 sentence start; «(Fig. 2)» suffix dropped from quote 3 as unverified) | AutomationBiasReview | check_numbers.py + normalized quote grep | pass | 2026-12-23 |
| V37 | CrossRef 10.3389/fpsyg.2021.604977 = Kohn/de Visser/Wiese/Lee/Shaw, Frontiers in Psychology 12, Article 604977, published 2021-10-19 | TrustMeasureReview | CrossRef + OpenAlex | match | OpenAlex cited_by_count 520 (2026-12-23), matches summary header |
| S44 | TrustMeasureReview summary check: 16 numbers, 4 flags — all §2.2 thesis section refs, kept with reason per S39/S40; quotes 6/6 verbatim via normalization (first quote split across pp.17-18 by running header, cited as such; «18%» Monfort figure p.18 verified in text) | TrustMeasureReview | check_numbers.py + normalized quote grep | pass | 2026-12-23 |
| V38 | TrustCodeTools | references.bib | CrossRef search: published version doi:10.1145/3630106.3658984 — Wang/Cheng/Ford/Zimmermann, FAccT 2024, pp. 1475-1493 (arXiv 2305.11248v2 PDF matches); CrossRef cited 99, OpenAlex (arXiv record) 201 | match | 2026-12-23 | — | — |
| S45 | TrustCodeTools | summary check | check_numbers: 11 numbers, 8 flags — all are thesis section refs (§2.6/§2.7 incl. header Section cell), kept with reason per S39/S40; quotes 16 probes + 2 long forms verbatim (arXiv preprint text clean, no page-split issues); pages from running headers | 2026-12-23 | — | — |
