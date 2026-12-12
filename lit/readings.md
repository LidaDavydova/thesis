# Reading list — Lidia Davydova

What to read next, and how deeply. Tier decides which summary template applies.

Signed off 2026-12-12 (agent, under Lidia's delegation): the 12 Tier-1 rows below are
promoted to the backlog in `status.md`; Tier 2/3 stay as the reading wish-list.

Updated: 2026-12-09

All rows are **proposals from the agent, pending Lidia's sign-off** — drop,
promote or re-key before they enter `status.md`. Keys are provisional.
Provenance: OpenAlex search, 2026-12-09, queries from `topic.md` (raw results
`.agent/scratch/oa_results.tsv`; Semantic Scholar API blocked from this IP,
retry behind proxy 1081). Citation counts are OpenAlex, coarse. Papers
already in `references.bib` were found by these same queries and excluded —
the search hits the existing corpus, which is a good sanity signal.

## Tier 1 — read in full

Everything the thesis argument rests on. Full summary, quotes, limitations, snowball refs.

| Key | Title | Section | Why it is Tier 1 |
|-----|-------|---------|------------------|
| Schemmer2023Knowing | Knowing About Knowing: An Illusion of Human Competence Can Hinder Appropriate Reliance on AI Systems (CHI 2023, ~223 cites, 10.1145/3544548.3581025) | 2.2, 2.5 | Metacognitive failure as the reason people over-rely — direct foundation for gating verification on user confidence |
| AsConfidenceAligns | As Confidence Aligns: The Effect of AI Confidence on Human Self-confidence (CHI 2025, ~97 cites, 10.1145/3706598.3713336) | 2.5 | How displayed AI confidence moves human confidence — confounder and design input for a confidence-gated policy |
| LLMSearchDecide | Effects of LLM-based Search on Decision Making: Speed, Accuracy, and Overreliance (CHI 2025, ~101 cites, 10.1145/3706598.3714082) | 2.2, 2.4 | Speed–accuracy–overreliance trade-off measured with an LLM in the loop — closest measured cousin of RQ1/RQ2 |
| CFFPartialInfo | Cognitive Forcing for Better Decision-Making: Reducing Overreliance on AI Systems Through Partial Information (PACMHCI 2025, ~76 cites, 10.1145/3710946) | 2.3.2 | Post-Buçinca cognitive forcing with partial information — the intervention class the static arm resembles |
| ApproRelianceReview | Do People Appropriately Rely on AI-Advice? An Analytical Review of HCI Research on Human-AI Decision-Making (CHI 2026, ~33 cites, 10.1145/3772318.3791467) | 2.1, 2.2 | Fills the 'TBD appropriate-reliance survey' gap in topic.md |
| AutomationBiasReview | Exploring Automation Bias in Human-AI Collaboration: A Review and Implications for Explainable AI (AI & Society 2025, ~507 cites, 10.1007/s00146-025-02422-7) | 2.2 | Places the study in the automation-bias lineage behind Lee & See |
| TrustMeasureReview | Measurement of Trust in Automation: A Narrative Review and Reference Guide (Frontiers in Psychology 2021, ~488 cites, 10.3389/fpsyg.2021.604977) | 2.2 | Fills the 'TBD trust measurement' gap; helps justify the reliance-over-trust choice |
| WhoValidates | Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences (UIST 2024, ~444 cites, 10.1145/3654777.3676450) | 2.4 | Verification cost of LLM output as an explicit research object |
| TrustCodeTools | Investigating and Designing for Trust in AI-Powered Code Generation Tools (FAccT 2024, ~185 cites, 10.1145/3630106.3658984) | 2.6, 2.7 | Trust studies in the exact application domain — code generation |
| OverrelianceStudentsReview | The Effects of Over-Reliance on AI Dialogue Systems on Students' Cognitive Abilities: A Systematic Review (Smart Learning Environments 2024, ~3281 cites, 10.1186/s40561-024-00316-7) | 2.7 | The education-side overreliance evidence base |
| StudentAgency | Impact of AI Assistance on Student Agency (Computers & Education 2023, ~1009 cites, 10.1016/j.compedu.2023.104967) | 2.7 | Agency/engagement framing of assistance dependence in CS education |
| MetacogProgEd | Metacognition and Self-Regulation in Programming Education: Theories and Exemplars of Use (TOCE 2022, ~201 cites, 10.1145/3487050) | 2.7 | Why students' self-assessment is weak evidence — justifies measuring confidence per trial |

## Tier 2 — key sections

Abstract, method and results. Comparisons, benchmarks, adjacent approaches.

| Key | Title | Section | What to extract |
|-----|-------|---------|-----------------|
| ConfCalibSurvey | A Survey of Confidence Estimation and Calibration in Large Language Models (NAACL 2024, ~604 cites, 10.18653/v1/2024.naacl-long.366) | 2.5 | LLM-side confidence vs human-side; gating signal options and caveats |
| CFFExecPlans | An Experimental Comparison of Cognitive Forcing Functions for Execution Plans in AI-Assisted Writing (arXiv 2026, 10.48550/arxiv.2601.18033) | 2.3.4 | Experimental CFF comparison design, effect sizes, measures |
| ExplFairReliance | Explanations, Fairness, and Appropriate Reliance in Human-AI Decision-Making (CHI 2024, ~179 cites, 10.1145/3613904.3642621) | 2.3.1 | Recent evidence on whether explanations produce appropriate reliance |
| IncidentalLearning | Do People Engage Cognitively with AI? Impact of AI Assistance on Incidental Learning (IUI 2022, ~263 cites, 10.1145/3490099.3511138) | 2.4, 2.7 | Cognitive-effort measures under assistance; learning-cost angle |
| AIDelegation | Human-AI Collaboration: The Effect of AI Delegation on Human Task Performance and Satisfaction (IUI 2023, ~203 cites, 10.1145/3581641.3584052) | 2.3.3 | Selective delegation conditions — adaptive-arm comparators |
| PlanThenExecute | Plan-Then-Execute: An Empirical Study of User Trust and Team Performance When Using LLM Agents (CHI 2025, ~132 cites, 10.1145/3706598.3713218) | 2.6 | Trust measures in LLM-agent teams |
| CodeAssistReview | AI Code Assistants in Programming Education: A Narrative Literature Review (Education Sciences 2026, 10.3390/educsci16060961) | 2.7 | Fresh survey — cross-check the 2.7 narrative, snowball source |
| DesirableAITA | Desirable Characteristics for AI Teaching Assistants in Programming Education (ITiCSE 2024, ~159 cites, 10.1145/3649217.3653574) | 2.7 | What students/teachers want from help systems — design rationale |

## Tier 3 — skim

Abstract and conclusion. Background and surveys that provide context but no argument.

| Key | Title | Section |
|-----|-------|---------|
| XAIDead | Explainable AI is Dead, Long Live Explainable AI! (FAccT 2023, ~365 cites, 10.1145/3593013.3594001) | 2.3.1 |
| UnderrelianceMed | Underreliance Harms Human-AI Collaboration More Than Overreliance in Medical Imaging (preprint, 10.31219/osf.io/4wv8j) | 2.2 |
| TrustToReliance | From Trust to Appropriate Reliance: Measurement Constructs in Human-AI Decision-Making (arXiv 2026, 10.48550/arxiv.2604.23896) | 2.2 |
| Complementarity | Complementarity in Human-AI Collaboration: Concept, Sources, and Evidence (EJIS 2025, ~260 cites, 10.1080/0960085x.2025.2475962) | 2.4 |
