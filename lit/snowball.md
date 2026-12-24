# Snowballing — <Student Name>

References harvested from papers already summarised. A work cited by three or more of them
is almost always a foundation the review cannot omit.

Updated: 2026-12-24 (format audit: all Backward rows normalised to the 5-column header)

## Frequently cited

Sorted by count. Three or more means fetch it now.

| Cited work | Count | Cited by | Have it |
|------------|-------|----------|---------|

## Backward

References extracted from the papers in `summaries/`.

| Source paper | Cited work | Year | Why it matters | Action |
|--------------|------------|------|----------------|--------|
| He2023Knowing | Schaffer et al. 2019 «I Can Do Better than Your AI» (IUI) | 2019 | familiarity → less reliance; RAIR/RSR metric taxonomy the thesis can reuse | check if in status.md, else fetch |
| He2023Knowing | Dietvorst et al. 2015 algorithm aversion (JEP:General) | 2015 | mechanism for tutorial harm to underestimators; seminal, pre-2018 exception | fetch |
| He2023Knowing | Kruger & Dunning 1999 | 1999 | already `KrugerDunning1999` in repo | got it |
| He2023Knowing | Gadiraju et al. DKE in crowdwork | 2019? | self-assessment-as-indicator operationalization | check year, then fetch |
| AsConfidenceAligns | Bang et al. 2017 «Confidence matching in group decision-making» (Nature Human Behaviour) | 2017 | original confidence-alignment effect the AI study builds on | fetch |
| AsConfidenceAligns | Pescetelli & Yeung 2022 (Collective Intelligence) | 2022 | confidence adoption in advice aggregation, pre-AI baseline | fetch |
| AsConfidenceAligns | Ma et al. 2024 CHI «Are You Really Sure?» | 2024 | self-confidence calibration in AI-assisted decisions — very close to §2.4/2.5 | check if in status.md, else fetch (high) |
| AsConfidenceAligns | Chong et al. 2022 (Computers in Human Behavior) | 2022 | prior AI-confidence effect on self-confidence the paper extends | check if in status.md, else fetch |
| LLMSearchDecide | Vasconcelos, Bansal, Fourney, Liao, Vaughan — uncertainty highlighting in AI code completions (TOCHI 2024) | 2024 | code-context sibling of the Exp 2 cue | check repo, then fetch |
| LLMSearchDecide | Tankelevitch et al. — metacognitive demands and opportunities of generative AI (CHI 2024) | 2024 | §2.5 neighbor | check repo, then fetch |
| LLMSearchDecide | Liu, Zhang, Liang — evaluating verifiability in generative search engines (arXiv:2304.09848) | 2023 | pairs with Fok2023Verifiability | fetch |
| LLMSearchDecide | Passi & Vorvoreanu — overreliance on AI literature review (MSR 2022) | 2022 | likely covers §2.2 consensus | check |
| CFFPartialInfo | Bunt, Lount, Lauzon 2012 IUI «Are explanations always important?» (doi:10.1145/2166966.2166996) | 2012 | HIGH for §2.3: deployed-systems evidence that explanation value depends on cost | fetch |
| CFFPartialInfo | Salimzadeh, He, Gadiraju 2023 UMAP «A Missing Piece in the Puzzle: Considering the Role of Task Complexity in Human-AI Decision Making» (doi:10.1145/3565472.3592959) | 2023 | HIGH: difficulty moderates reliance, backbone of the stratify-by-difficulty argument | fetch |
| CFFPartialInfo | Lai et al. 2023 CSCW «Selective Explanations» (doi:10.1145/3610206) | 2023 | sibling of partial explanations (which parts to show) | check |
| CFFPartialInfo | Danry et al. 2023 CHI «Don't Just Tell Me, Ask Me» (doi:10.1145/3544548.3580672) | 2023 | question-framed explanations as cognitive forcing | check |
| WhoValidates | Vasconcelos et al. «Explanations can reduce overreliance on AI systems during decision-making» (Proc. ACM HCI 7 CSCW) | 2023 | HIGH for §2.2/§2.3; distinct from Buçinca et al., which is already in the repo | got it — `Vasconcelos2022` already in repo |
| WhoValidates | SPADE (Shankar et al. 2024, arXiv:2401.03038) | 2024 | offline baseline in WhoValidates, programmatic validator synthesis | check then fetch |
| WhoValidates | AutoCalibrate / «Calibrating LLM-based evaluator» (Liu et al. 2023, arXiv:2309.13308) | 2023 | settled-criteria contrast at the core of §8.1 | check then fetch |
| WhoValidates | GradeScope (Singh et al. 2017, ACM L@S) | 2017 | rubric-in-flux echo, education link for §2.7 | check then fetch |
| WhoValidates | Wang et al. «Large Language Models are not Fair Evaluators» (arXiv:2305.17926) | 2023 | self-validation bias, §2.4 support | check |
| ApproRelianceReview | Kim et al. 2024 FAccT «I'm Not Sure, But...» LLM uncertainty expression (doi:10.1145/3630106.3658941) | 2024 | HIGH §2.4: verbalised LLM uncertainty → reliance, the only LLM study in their corpus | fetch |
| ApproRelianceReview | Eckhardt et al. 2025 ACM Comput. Surv. 58(6) survey of AI reliance | 2025 | sibling review for §2.2 definitions | check |
| ApproRelianceReview | Cabitza et al. 2023 CHI «AI Shall Have No Dominion» (doi:10.1145/3544548.3581095) | 2023 | technology dominance, white-box paradox source (§2.3) | fetch |
| ApproRelianceReview | Springer & Whittaker 2019 IUI progressive disclosure (doi:10.1145/3301275.3302322) | 2019 | layered-disclosure design precedent for the evidence panel | fetch |
| ApproRelianceReview | Schoeffer 2025 JAIR appropriateness-of-reliance framework (doi:10.1613/jair.1.15873) | 2025 | formal metrics of appropriateness | check |
| AutomationBiasReview | Kupfer et al. 2023 *Frontiers in Psychology* verification intensity (doi:10.3389/fpsyg.2023.1118723) | 2023 | HIGH: the verification-effort-as-lever experiment behind §2.3 | fetch |
| AutomationBiasReview | Horowitz & Kahn 2024 *Int. Studies Quarterly* AI literacy and reliance (check exact vol.) | 2024 | HIGH: moderate-literacy overreliance band, §2.2 caution on user training | fetch |
| AutomationBiasReview | Cabitza et al. 2024 *Artificial Intelligence in Medicine* pro-hoc systems (AIM 150:102819) | 2024 | HIGH: supportive+contradictory cases = evidence-panel precedent | fetch |
| AutomationBiasReview | Lyell & Coiera 2017 *JAMIA* automation bias and information retrieval design (doi:10.1093/jamia/ocw105) | 2017 | verification-complexity-of-interface origin for §2.3 | check |
| AutomationBiasReview | Steyvers & Kumar 2024 *JAIR* human-AI decision making: three challenges (doi:10.1613/jair.1.17023 — verify) | 2024 | framing cite for §2.2 | check |
| TrustMeasureReview | Mayer, Davis & Schoorman 1995 *Acad. Manage. Rev.* 20(4) integrative model of organizational trust | 1995 | the construct model every TiA measure maps onto (§2.2 vocabulary anchor) | fetch |
| TrustMeasureReview | Bahner, Hüper & Manzey 2008 *IJHCS* 66:688-699 misuse of automated decision aids (doi:10.1016/j.ijhcs.2008.06.001) | 2008 | HIGH: complacency + automation bias + training, sibling evidence for §2.2/§2.3 | fetch |
| TrustMeasureReview | Van Dongen & Van Maanen 2013 *IJHCS* 71:410-424 framework for explaining reliance on decision aids (doi:10.1016/j.ijhcs.2012.10.018) | 2013 | compliance-vs-agreement distinction behind our reliance measure | fetch |
| TrustMeasureReview | Yang et al. 2017 *HRI* user experience and transparency effects on trust | 2017 | «area under the trust curve» dynamic-measurement cite | check |
| TrustMeasureReview | Kohn et al. 2020 survey of trust measurement practice (31% custom scales) | 2020 | the fragmentation statistic source for §2.2 | check |
| TrustCodeTools | Barke et al. «Grounded Copilot» interaction modes (arXiv:2206.15000; published version venue — verify, PACMPL/FSE?) | 2022 | HIGH §2.6: exploration-vs-verification modes of Copilot use | fetch |
| TrustCodeTools | Mozannar et al. 2023 «Reading Between the Lines» user costs in AI-assisted programming (arXiv:2210.14306) | 2023 | HIGH §2.3: models verification/interaction COSTS quantitatively | fetch |
| TrustCodeTools | Liao & Sundar 2022 FAccT trust affordances communication perspective (doi:10.1145/3531146.3533182) | 2022 | origin of the trust-affordance term used in §2.6 | fetch |
| TrustCodeTools | Perry et al. 2022 «Do Users Write More Insecure Code with AI Assistants?» (doi:10.48550/arXiv.2211.03622) | 2022 | §2.6 outcome evidence, already cited inside Denny2024 notes | check |
| TrustCodeTools | Vereschak et al. 2021 trust-measurement survey (doi:10.1145/3476068) | 2021 | sibling of TrustMeasureReview for §2.2 measure taxonomy | check |
| OverrelianceStudentsReview | Ahmad et al. 2023 *Humanities & Social Sciences Communications* 10:1817 AI use, laziness, decision-making (doi:10.1057/s41599-023-01787-8) | 2023 | HIGH: the 285-student 68.9%/27.7% harm stats behind §2.7 | fetch |
| OverrelianceStudentsReview | Malik et al. 2023 *IJER Open* 5:100296 student perceptions of ChatGPT harms (doi:10.1016/j.ijedro.2023.100296) | 2023 | HIGH: the 75/73/70/69/40% prevalence numbers for §2.7 | fetch |
| OverrelianceStudentsReview | Li & Little 2023 *J. Am. Coll. Radiology* 20(11):1126-1130 appropriate reliance in radiology education (doi:10.1016/j.jacr.2023.04.019) | 2023 | HIGH: appropriate reliance measured in an education setting, novice-vulnerability warrant | fetch |
| OverrelianceStudentsReview | Khalil & Er 2023 arXiv:2302.04335 «Will ChatGPT get you caught?» plagiarism detection | 2023 | <15% Turnitin detection original | check |
| OverrelianceStudentsReview | Kim et al. 2023 arXiv:2304.02625 explainable AI writing-assistant feedback for non-native writers | 2023 | oversimplified-explanations-increase-reliance original | check |
| StudentAgency | Kirsh 2005 metacognition, distributed cognition and visual media design | 2005 | theoretical frame for outsourced regulation (§2.7) | fetch |
| StudentAgency | Molenaar 2022 *Eur. J. Information Systems* 57:632-645 hybrid human-AI learning technologies | 2022 | control-distribution framing for §2.7 design argument | fetch |
| StudentAgency | Darvishi et al. 2022 *L@S* training+self-monitoring+AI peer review (prior phase of the RCT) | 2022 | intervention detail for §2.7 | check |
| StudentAgency | Kulkarni, Bernstein & Klemmer 2015 PeerStudio *L@S* | 2015 | scaffolded peer review origin, self-monitoring precedent | check |
| MetacogProgEd | Prather et al. 2020 ICER «What do we think we think we are doing?» (doi:10.1145/3372782.3406263) | 2020 | HIGH: predecessor depth-review theses corpus built on | fetch |
| MetacogProgEd | Loksa et al. 2016 CHI metacognitive model of debugging (doi:10.1145/2858036.2858252) | 2016 | HIGH: six-stage model behind the test-case-scaffold bound | fetch |
| MetacogProgEd | Craig et al. 2019 ChEC «Answering the correct question» (doi:10.1145/3300115.3309529) | 2019 | HIGH: n=831 within-subject prediction/estimation stage | fetch |
| MetacogProgEd | Murphy & Tenenberg 2005 SIGCSE calibration in intro CS (doi:10.1145/1067445.1067488) | 2005 | HIGH: calibration-of-confidence origin for self-assessment prompts | fetch |
| MetacogProgEd | Lee & Liao 2021 SIGCSE confidence estimates (doi:10.1145/3408877.3432377) | 2021 | students' confidence-vs-correctness measurement | check |
| MetacogProgEd | Xie et al. 2019 CSE labeled-practice metacognitive prompts (doi:10.1080/08993408.2019.1565235) | 2019 | prompt-measured understanding gain | check |
| Fok2023Verifiability | Miller 2023 FAccT «Explainable AI is Dead, Long Live Evaluative XAI!» (doi:10.1145/3593013.3594061 — verify) | 2023 | HIGH: source of the evaluative-XAI term the evidence panel answers to | fetch |
| Fok2023Verifiability | Laughlin & Ellis 1986 JESP intellective vs judgmental tasks (doi:10.1016/0022-1031(86)90041-1 — verify) | 1986 | demonstrability theory behind §2.4 task-verifiability argument | check |
| Fok2023Verifiability | Chen, Zaharia & Zou 2023 FAccT «Machine Explanations and Human Understanding» | 2023 | why explanations fail (distillation/incomplete-mental-model account), §2.3.1 counterweight | fetch |

## Forward

Found through Semantic Scholar or Google Scholar "cited by" on core papers.

| Core paper | Citing work | Year | Why it matters | Action |
|------------|-------------|------|----------------|--------|

<!--
Action is one of: fetch (goes to download.md), got it, skip with a reason.
"Skip" without a reason is not a decision, it is an omission that will be questioned.
-->
