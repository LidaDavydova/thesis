# StudentAgency

| Field | Value |
|---|---|
| Key | `StudentAgency` |
| Authors | Ali Darvishi, Hassan Khosravi, Shazia Sadiq, Dragan Gašević, George Siemens |
| Venue | Computers & Education 210:104967 (Elsevier; online 30 Nov 2023, issue Mar 2024) |
| Rank | Q1 journal (Computers & Education, CORE-adjacent top journal in edtech) |
| Citations | CrossRef 633; OpenAlex 1106 (2026-12-23) |
| Section | 2.7 |
| Tier | 1 — read in full |

## Contribution

The largest randomised field experiment on AI assistance in education to date: **1,625
undergraduates across 10 courses** on the RiPPLE peer-review platform, four weeks with
AI prompts for all (equivalence confirmed), then randomisation into AI-continued,
prompts-removed (NR), self-monitoring checklist (SR), and hybrid AI+checklist (SAI)
groups over 11,243 peer reviews. Measuring review behaviour (flagged-review rate,
semantic relatedness, genericness, length, time, peer likes), it answers three RQs and
lands two headline results: **students relied on rather than learned from AI assistance**
(removing AI degrades feedback quality with medium-large effects), and the **hybrid
condition buys nothing over AI alone** — the checklist's self-regulation is overshadowed
when AI prompts are present. The paper is the thesis' scale-warrant that AI assistance
erodes student agency, and simultaneously the demonstration that a cheap self-monitoring
scaffold alone only partially fills the gap.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 5 | Rely-vs-learn is overreliance operationalised behaviourally in students: AI-removal degradation (d = 0.61 flag rate) is dependence measured, not attituded (pp. 8-9) |
| Verification-as-cost | 3 | Self-monitoring checklist as low-cost replacement scaffold, cognitive-load overshadowing as the hybrid-null mechanism (p. 10); no verification-effort measurement itself |
| Code/LLM context | 1 | The AI in the experiment is pre-LLM: rule-based suggestion detection + SBERT + GLEU (p. 5); LLMs appear only in framing (see Limitations) |
| Experimental method | 5 | Randomised controlled field experiment, n = 1,625, phase-1 equivalence tests, omnibus ANOVA + Tukey HSD + Cohen's d, course-level replication across all 10 courses (pp. 6-8, App. A-B) |
| Education relevance | 5 | Higher-education authentic setting, student agency/SRL as the dependent construct, ten real courses (pp. 1-6) |

**19/20 — HIGH.** RQ link: the central §2.2/§2.7 citation — empirical proof that students
offload cognition to AI assistance rather than learning from it, that self-regulation
prompts only partially substitute, and that hybrids collapse toward the dominant AI
scaffold, which is exactly the design problem a verification-evidence panel must solve
(support judgement instead of replacing it).

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | Between-subjects randomised controlled field experiment inside a production platform (RiPPLE), 2020 second semester (pp. 4-6) |
| Participants | 1,625 undergraduates, 10 courses (Humanities & Social Sciences, Health & Behavioural Science, Medicine, Business, Engineering) (p. 6) |
| Phases | Phase 1: 4 weeks, 16,007 reviews, all groups with AI assistance; phase-2 randomisation to AI / NR / SR / SAI over 11,243 reviews on 3,573 resources (pp. 6, 13) |
| AI assistance | Three quality-control functions: rule-based Suggestion Detection, SBERT relatedness score, GLEU similarity guard; student may edit or confirm the prompted feedback (pp. 4-5) |
| Outcomes | Flagged rate (agency), similarity (genericness), relatedness (specificity), length, time, peer likes — mapped to Winne's COPES (pp. 6-7) |
| Analysis | Phase-1 equivalence ANOVAs (all n.s.), phase-2 one-way ANOVA F(3,1621) + Tukey HSD + Cohen's d; replication view per course (pp. 8, 13, App. B) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Reliance, not learning | removing AI worsened flagged rate 0.14→0.31 (d = 0.61), genericness 0.28→0.32 (d = 0.30), specificity 0.31→0.27 (d = 0.33), length 23.38→19.43 words (d = 0.28); time and likes unchanged | 9 |
| Checklist partially fills the gap | SR flag rate 0.26 — worse than AI (d = 0.45) but better than NR; genericness d = 0.23 (p = .008); relatedness d = 0.30 | 9-10 |
| Checklist rescues length | SR length 23.06 ≈ AI 23.38 (d = 0.02, p = .988) — the one outcome SRL fully maintained | 10 |
| Hybrid adds nothing | AI vs SAI: no significant difference on any measure; SAI longest comments as a non-significant trend (25.67, d = 0.16, p = .090) | 10 |
| Overshadowing mechanism | detailed AI prompts occupy cognitive resources needed to use the checklist (Paas/Sweller account of the SAI null) | 10 |
| Quality-for-machine ≠ quality-for-peers | removing prompts increased peer like-rate: «the focus of the AI group on satisfying the criteria of the AI prompts rather than being constructive» | 11 |
| Agency effect is behavioural | all headline effects measured in review artefacts (11,243 reviews), not questionnaires | 6-9 |
| Robustness | same trend in all 10 courses (like-rate the only inconsistent measure); phase-1 group equivalence all n.s. | 12-13, App. B |

## Quotes

> "students tended to rely on rather than learn from AI assistance. If AI assistance was
> removed, self-regulated strategies could help fill the gap but were not as effective as
> AI assistance." (p. 1)

> "hybrid human-AI approaches that complement AI assistance with self-regulated strategies
> (SAI) were not more effective than AI assistance on its own." (p. 1)

> "an ontological concept that refers to, among other things, the capability to exercise
> choice in reference to preferences" (Winne 2006, as cited p. 2)

> "the focus of the AI group on satisfying the criteria of the AI prompts rather than
> being constructive" (p. 11)

> "the influence of a self-monitoring checklist in reducing the impact of the machine on
> students writings and increasing the humanisation of their feedback" (p. 11)

> "There is still a need for improvement in the areas of the proper control distribution
> between learners and AI" (p. 11)

## Limitations

Authors' own (pp. 11-12): 8-week horizon (no long-term agency decay measurement); **no
never-AI control group** — the NR group had four weeks of AI first, so the reliance
contrast is a withdrawal comparison; quantitative-only design (no qualitative evidence on
why); the null hybrid may reflect the particular combination design; data cannot be shared
(permissions). Not admitted, opening for the thesis: the headline "rely not learn" is
measured on *feedback-writing* performance, not on the students' own learning gains —
agency is proxied, not observed in transfer; the deployed AI is a rule-based/SBERT/GLEU
pipeline that gives verdicts-with-prompts, i.e. exactly the verdict-replacing design the
thesis contrasts with evidence-showing designs; all prompts were generic criteria, so the
paper never tested whether showing *evidence* (rather than instructions) preserves agency —
the thesis' verification panel sits in this untested cell; pre-LLM data (2020) yet the
conclusion is stated conversationally for modern assistants.

## Takeaway

For §2.7 this is the load-bearing empirical citation: at scale, in real courses, AI
assistance produces behavioural dependence (quality collapses when it is withdrawn while
time-on-task stays flat), and self-generated regulation only partially substitutes — so
agency-protecting design must do more than prompt students to self-check. The overshadowing
null (hybrid ≈ AI alone) warns the thesis that merely *adding* self-assessment to an
AI-verdict tool may change nothing: what must change is what the AI *displays* — evidence
for the student to judge, not instructions to satisfy. The like-rate twist supplies the
perverse-incentive argument (optimising for the machine's criteria degrades human-facing
quality), and the missing never-AI baseline is one concrete way the thesis pilot's design
improves on this study.

## Snowball

Backward: Kirsh 2005 (distributed metacognition — the conceptual frame for outsourcing
regulation); Molenaar 2022 (hybrid human-AI learning technologies, *Eur. J. of
Information Systems* 57:632-645 — control-distribution framing); Darvishi et al. 2022
*L@S* (prior phase of this RCT); Kulkarni, Bernstein & Klemmer 2015 PeerStudio (*L@S* —
scaffolded peer review origin); Winne 2006 (*Educational Psychologist* 41(1):5-17 — agency
definition); Baars et al. 2020 (*Educational Psychology Review* — effort↔learning).
Forward: the paper's OpenAlex record (count in the header) to triage later.
