# Fok2023Verifiability

| Field | Value |
|---|---|
| Key | `Fok2023Verifiability` |
| Authors | Raymond Fok, Daniel S. Weld |
| Venue | AI Magazine 45(3):317–332 (AAAI; published 2024-07; read arXiv v4, 1 Feb 2024) |
| Rank | Q1 journal (AAAI/Wiley) |
| Citations | CrossRef 51; OpenAlex 208 (2026-12-23) |
| Section | 2.4 |
| Tier | 1 — read in full |

## Contribution

A theory-and-evidence paper that resolves the contradictory literature on whether AI
explanations help human decision-making by introducing a single discriminating variable:
**verifiability**. An explanation can improve team performance only if it lets the human
*verify the correctness of the AI's recommendation* — the way a graph-maze path or a
Quizbowl rationale can — rather than merely expose the decision *process* (feature
importances, rationales). Auditing ~29 AI-advised decision studies (Table 1), the authors
find only five explanation-task pairs where the explanation actually verifies the answer;
the celebrated "complementary performance" successes concentrate there, and several
positive results are confounded (AI advice plus confidence alone sufficed). They formalise
verification as an NP-certificate-like notion along a cost spectrum — a partial, 90%-
correct explanation can still help *if it lowers verification cost enough* — separate
*demonstrability* (task verifiability, Laughlin's intellective vs judgmental distinction)
from explanation form, split "appropriate reliance" into outcome-graded and strategy-graded
readings (and recommend the latter, or abandoning the term), and conclude that the field
should rebuild explanation design around verification: **evaluative XAI** — evidence that
supports *and* refutes options, keeping the human active — plus cheaper engagement.

## Relevance

| Dimension | Score | Reason |
|---|---|---|
| Construct match | 4 | Defines reliance vocabulary the thesis inherits (appropriate reliance critique, over/under-reliance, complementary performance pp. 4-8) but runs no overreliance experiment |
| Verification-as-cost | 5 | The verification-cost theory itself: certificate analogy, verification spectrum, "sufficiently lowering the cost of verification" (p. 5), partial evidence suffices when cheap (p. 5), evaluative XAI as engagement-cost reducer (p. 8) — the frame of §2.4 and §3 design |
| Code/LLM context | 2 | Synthesis predates code-LLM evidence: one interactive-LLM study in Table 1 (Bowman MCQA); tasks are maze/recidivism/sentiment/ODQA |
| Experimental method | 2 | No new experiment — perspective paper with a hand-audit table (no inter-rater reliability); the maze argument is conjecture stated as hypotheses (p. 5) |
| Education relevance | 1 | No educational setting or learners anywhere |

**14/20 — HIGH.** RQ link: backbone warrant for §2.4 — the only mechanism by which
explanations demonstrably help is enabling verification, and verification cost is a
designable variable. The thesis evidence panel is exactly the proposed intervention
(support-or-refute evidence, p. 8), and objective program tests are the certificate the
paper says most domains lack — which positions the pilot as the controlled test the
synthesis calls for (§2.8 gap).

## Method and validation

| Aspect | What the paper does |
|---|---|
| Type | Theory/perspective + systematic audit of prior results (no new subjects) |
| Audit | Table 1: ~29 study-task rows scored on whether explanation verifies the recommendation (✓✓ only five rows); confound flags where AI advice+confidence alone sufficed |
| Formal frame | Verification-as-certificate analogy (NP), verification-cost spectrum; maze example where a partial 90% path suffices when cost drops (p. 5) |
| Task taxonomy | Demonstrability: intellective vs judgmental tasks after Laughlin & Ellis (p. 9); four conditions for a task to be demonstrable (p. 9) |
| Construct work | Outcome-graded vs strategy-graded "appropriate reliance"; outcome-graded reading breaks under aleatoric uncertainty (doctor example, p. 7) |

## Findings

| Finding | Value | Page |
|---|---|---|
| Core claim | explanations engender complementary performance only when they efficiently verify the recommendation | 1 |
| Audit yield | only five of ~29 audited explanation-task pairs provide genuine verification of the answer | 2 |
| Complementary performance | team (AI + human) beats both alone; "the holy grail" of human-AI decision research | 4, 8 |
| Maze limit | without verifiable explanation: blind trust or disregard — neither produces complementary performance | 5 |
| Cost lever | a *partial* (≈90%-correct) path explanation helps when it sufficiently lowers verification cost | 5 |
| Two failure modes | "Plausible but wrong" and "Right for the wrong reason" explanations mislead even active verifiers | 6 |
| Appropriate reliance is overloaded | outcome-graded version fails under aleatoric uncertainty (unlucky outcome ≠ misuse); authors prefer strategy-graded reliance — calibrated to expectation sources — or dropping the term | 7-8 |
| Aleatoric limit | even a 99.999%-accurate AI cannot be trusted on any single decision by a 60%-accurate human verifier; among 1,000 possible classes the wrong advice can still look right | 8 |
| Evaluative XAI | present evidence to support *and* refute several options, forcing the human to stay active — reframed cognitive forcing | 8 |
| Engagement costs | cognitive forcing/expectation-setting work but are effortful; verifiable explanations can lower their cost and improve effectiveness | 8 |
| Demonstrability | four conditions a task must meet for collective verification; judgmental tasks (recidivism, HR) lack them by nature | 9 |
| Field mandate | reevaluate how far integrated explanations actually facilitate verification | 10 |

## Quotes

> "AI explanations cannot foster appropriate reliance and engender complementary
> performance in decision making, except in the rare instances in which they efficiently
> verify the AI's recommendation." (p. 1)

> "Without the explanation, a human cannot verify the AI's recommendation short of solving
> the maze themselves. Thus the human must adopt a policy of blind trust or disregard the
> AI's advice-neither of which produce complementary performance." (p. 5)

> "by sufficiently lowering the cost of verification" (p. 5)

> "generate and present evidence to support or refute several of the options, forcing the
> human to remain active in forming the final decision" (p. 8)

> "By reducing the costs of engagement, verifiable explanations may improve the
> effectiveness of these strategies." (p. 8)

> "we should reevaluate the extent to which the AI explanations we often integrate into
> our decision making systems facilitate verification." (p. 10)

## Limitations

Authors' own: scope is single-instance AI-advised decision-making — explanation uses
outside it (debugging, discovery, GDPR-style accountability) are set aside; the maze
optimality results are conjectures, not proofs; Table 1 was coded by the authors alone,
no inter-rater reliability. Not admitted, opening for the thesis: no new data and no
quantitative synthesis — the audit is a hand classification of heterogeneous studies, and
"verification" is operationalised only in toy tasks (maze, QA) where certificates exist;
whether students actually verify with supplied evidence on *code* — where unit tests are
near-perfect certificates — remains untested. The thesis pilot sits exactly in this gap.

## Takeaway

For §2.4 this is the framing citation: explanations help *only* by enabling verification,
and the cost of verification is the design variable — the evidence panel is presented as
its deliberate reduction, and Fok & Weld's evaluative-XAI prescription (support-and-refute
evidence that keeps the human deciding) is nearly a spec for the panel's layout. Their
strategy-graded reliance licenses the pilot's framing: reward calibrated reliance on
expectations, not luck-dependent outcomes. The certificate analogy is the thesis' bridge
between XAI (where verifiability is rare) and programming (where a passing test suite *is*
a certificate) — code tutoring is the unusually favourable domain for verification-based
interventions, which strengthens both §2.4 and the §2.8 gap statement. Caution to carry:
"plausible but wrong" evidence misleads even active verifiers — panel evidence must be
objective (tests, traces), never another generated rationale.

## Snowball

Backward: Bansal et al. 2021 CHI "Does the Whole Exceed Its Parts?" (complementary
performance measure, HIGH); Miller 2023 FAccT "Explainable AI is Dead, Long Live
Evaluative XAI!" (HIGH — the term the prescription borrows); Laughlin & Ellis 1986
JESP (intellective vs judgmental tasks, demonstrability theory); Chen, Zaharia & Zou
2023 FAccT (machine explanations and human understanding — why explanations fail).
Forward: 208 OpenAlex citations to triage later.
