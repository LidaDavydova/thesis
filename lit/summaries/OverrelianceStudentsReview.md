# OverrelianceStudentsReview

| Field | Value |
|---|---|
| Key | `OverrelianceStudentsReview` |
| Authors | Chunpeng Zhai, Santoso Wibowo, Lily D. Li |
| Venue | Smart Learning Environments 11:28 (Springer open access, 2024-06-18) |
| Rank | ESCI journal (Q1 in Education category) |
| Citations | CrossRef 1837; OpenAlex 3596 (2026-12-23; both implausible for a 14-article review — recorded as reported) |
| Section | 2.7 |
| Tier | 1 — read in full |

## Contribution

A PRISMA systematic review of **14 articles** (2017–2023, four databases) linking the
**ethical failures of generative AI dialogue systems** — hallucination, algorithmic bias,
plagiarism undetectability, privacy, transparency — to **students' over-reliance**, and
over-reliance to degraded **decision-making, critical thinking and analytical thinking**.
It supplies the education-side numbers: student-perceived harms at 69–75% prevalence
(Malik et al.), quantitative self-reported laziness and decision-making loss
(Ahmad et al.), fabricated-reference and detector-failure statistics, and a heuristic
theory of why students accept AI output: decision-making drifts to fast optimal solutions
while scrutiny costs cognitive effort and time. Its closing recommendation — future
studies must *measure* cognitive impacts of AI dialogue systems in education — is the
mandate the thesis pilot answers directly.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 4 | Over-reliance in the student/AI-dialogue setting, defined p.1 and dissected into five ethical drivers × three cognitive abilities (pp. 11, 18-19); the review itself measures nothing |
| Verification-as-cost | 3 | Frames acceptance as heuristic shortcut against costly scrutiny — «scrutinizing and establishing arguments requires significant cognitive effort and time» (p. 26); no verification manipulation or measurement |
| Code/LLM context | 2 | Generative dialogue systems central, but writing/paraphrase/research tasks, not code (whole corpus) |
| Experimental method | 2 | Narrative-synthesis review of 14 mostly non-empirical articles; single conceptualising author, no κ, no quality appraisal (pp. 9-10, 32) |
| Education relevance | 5 | THE education-domain review: higher-ed students, curriculum/literacy recommendations, novice-vulnerability warrant (pp. 16-17, 23, 32) |

**16/20 — HIGH.** RQ link: §2.7's citable evidence that over-reliance in education is a
measured-worry (student prevalence stats), why it happens (heuristic-vs-effort frame), and
what the field asks for (measurement studies — the pilot). Its «compare AI ideas with your
own» mitigation is the closest named precedent to the self-assessment-then-evidence design.

## Method and validation

| Aspect | What the paper does |
|---|---|
| Design | PRISMA + five-step review procedure (Macdonald et al. 2023) + dimensional analysis (Kools et al. 1996) (pp. 7-11) |
| Sources | ProQuest 18, IEEE Xplore 22, ScienceDirect 16, Web of Science 14 = 70 identified (p. 10 Fig. 1) |
| Screening | 70 → duplicates/ineligible 17 → 55 → 40 sought, 5 not retrieved → 35 assessed → 21 excluded → **9 studies + 5 reports = 14 included** (p. 10) |
| Sampling frame | English full-text 2017–2023, generative-module dialogue systems for research/education, ethical-issue focus; editorials/opinion/dissertations excluded (Table 1, p. 8) |
| Analysis | six-step thematic content analysis; dimension → explanatory matrix → central lens «ethical issues of AI» (pp. 10-11) |
| Reliability | «dual screening» asserted (p. 10); author contributions show one conceptualising author, no κ reported (p. 32) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Over-reliance definition | «Overreliance on AI occurs when users accept AI-generated recommendations without question, leading to errors in task performance in the context of decision-making.» | 1 |
| Five ethical drivers | hallucination, algorithmic bias, plagiarism, privacy, transparency — each mapped to over-reliance and cognitive abilities across the 14 articles | 11, 18-19 |
| AI confabulation scale | of 178 AI-generated reference sources, 69 lacked a DOI and 28 could not be found in a Google search (Athaluri et al.) | 5 |
| Detectors fail | Turnitin/iThenticate detected plagiarism in fewer than 15% of literature-based essays (Khalil & Er; restated p. 21) | 5, 21 |
| Detector asymmetry | on 50 abstracts from 5 journals, ChatGPT-abstract detection reached 68% true positives but 14% false positives on authentic abstracts (Gao et al.) | 12, 20 |
| Student-perceived harms | 245 undergraduates / 25 institutions: reduced critical thinking 75%, excessive reliance 73%, misinformation 70%, unintentional plagiarism 69%, algorithmic bias 40% (Malik et al.) | 16 |
| Quantified self-report harm | 285 students (Pakistan/China, PLS-Smart): 68.9% increased laziness, 27.7% degraded decision-making from over-reliance (Ahmad et al.) | 23 |
| Chatbot reasoning depth | ChatGPT-3.5/4/Bard matched or underperformed students, with limited mechanistic reasoning (Watts et al.) | 20 |
| Explanation design backfires | «when explanations are overly simplified, it may result in an increased reliance on AI» (Kim et al.) | 16 |
| Novice vulnerability | «Those with lower subject matter expertise are particularly prone to trust the AI's advice, even when it is incorrect» (Li & Little) | 27 |
| Heuristic mechanism | decision-making tilts to fast optimal solutions; heuristics «inadvertently lead us to accept incorrect information as factual» | 24, 26 |
| Scrutiny cost | verifying arguments «requires significant cognitive effort and time» (Stromer-Galley et al.) | 26 |
| Mitigation named | «prompting learners to compare AI-generated ideas with their own, encouraging reflection on the biases present in AI outputs» | 27 |
| Field mandate | «Future studies should measure the cognitive impacts of using AI dialogue systems in educational settings» | 32 |

## Quotes

> "Overreliance on AI occurs when users accept AI-generated recommendations without
> question, leading to errors in task performance in the context of decision-making." (p. 1)

> "when explanations are overly simplified, it may result in an increased reliance on AI" (p. 16)

> "the effectiveness of decision-making abilities tends toward fast and optimal solutions
> rather than slow ones constrained by practicality" (p. 24)

> "scrutinizing and establishing arguments requires significant cognitive effort and time" (p. 26)

> "prompting learners to compare AI-generated ideas with their own, encouraging reflection
> on the biases present in AI outputs" (p. 27)

> "Future studies should measure the cognitive impacts of using AI dialogue systems in
> educational settings" (p. 32)

## Limitations

Authors' own (p. 32): only negative effects were sought (self-acknowledged asymmetry —
benefits enter only as context); higher-education context only, developmental age groups
ignored. Not admitted, opening for the thesis: the method is a narrative synthesis of 14
mostly non-empirical articles (9 studies, 5 reports) with no quality-appraisal instrument,
no effect sizes and a single conceptualising author behind a claimed «dual screening»;
attribution slips occur within the paper (the <15% detector figure is attributed to Khalil
& Er on p. 5 and to Dergaa et al. on p. 21), so its secondary statistics must be cited
from the review, not from the originals it mislabels; the student percentages are
perception self-reports, not behaviour; and nothing in the review manipulates or measures
verification — cognitive harm is inferred from correlations between use and self-report.
The thesis pilot's measured design answers exactly this gap.

## Takeaway

For §2.7 this is the education-domain anchor: it defines over-reliance in student AI-dialogue
use, quantifies the worry with student numbers (75% perceived critical-thinking erosion;
68.9% laziness; 27.7% decision-making loss), and explains acceptance as the cheap heuristic
beating costly scrutiny — the same cost logic the evidence panel attacks. Two design
warnings come out of it: oversimplified explanations *increase* reliance (so the panel must
show substantive evidence, not reassuring blurb), and novices trust wrong advice most (so
the participants most at risk are the target population). Its «compare AI ideas with your
own» mitigation is the literature's nearest relative of the pilot's self-assessment-then-
verify flow, named as a suggestion only — never tested — which the thesis can claim as the
gap it fills, along with the review's explicit call for measurement studies.

## Snowball

Backward: Ahmad et al. 2023 Humanities & Social Sciences Communications (the 285-student
laziness/decision-loss source — HIGH); Malik et al. 2023 International Journal of
Educational Research Open (the 245-student prevalence source — HIGH); Li & Little 2023
J Am Coll Radiol (appropriate reliance in radiology *education* — HIGH, rare intersection);
Kim et al. 2023 arXiv:2304.02625 (explanation design in AI writing assistants); Khalil & Er
2023 arXiv:2302.04335 (plagiarism-detection failure original); Grassini 2023 Education
Sciences (mimicry/dishonesty). Forward: 3596 OpenAlex citations to triage later.
