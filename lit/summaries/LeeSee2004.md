# LeeSee2004 — Trust in Automation: Designing for Appropriate Reliance

| Field | Value |
|-------|-------|
| Key | LeeSee2004 |
| Authors | John D. Lee, Katrina A. See |
| Venue | Human Factors 46(1), 2004, pp. 50-80 |
| Rank | Q1 (Scimago journal ranking, not re-checked) |
| Citations | 9827 (OpenAlex, 2026-12-11) |
| Section | Foundational framing, used from the review-introduction section through the trust and reliance section |
| Tier | 1 — full summary |

## Contribution

Integrative review and conceptual model of human-automation trust: defines trust as an
attitude distinct from reliance (a behavior), specifies appropriateness as calibration,
resolution and specificity, traces the bases of trust (performance, process, purpose)
and the analytic, analogical and affective processes that form it, and derives design
guidance for "trustable" automation — starting from the imperative to design for
appropriate trust, not greater trust (p. 25).

## Relevance to this thesis

| Dimension | 0-5 | Reason |
|-----------|-----|--------|
| Construct match (appropriate reliance/calibration) | 4 | Supplies the calibration/misuse/disuse vocabulary the chapter's reliance construct sits on |
| Verification as a cost | 3 | Engagement-effort and monitoring-cost economics already inside the model (Kirlik; eutactic monitoring) |
| Code / LLM context | 0 | 2004 supervisory-control automation, no language models |
| Experimental method | 2 | Synthesis review of experiments, no new study |
| Education relevance | 0 | None |

Total 9/20 — Verdict: MEDIUM. Framing anchor for the trust and reliance section rather
than an evidence paper:
the thesis borrows its vocabulary and the trust-not-reliance distinction, not its data.

## Method and validation

| Field | Value |
|-------|-------|
| Type | Narrative integrative review + conceptual model |
| Validation | Cross-disciplinary consistency (organizational, sociological, psychological, neurological literatures); quantitative claims quoted from cited experiments, not reanalysed |
| Subjects | n/a |
| Metrics | n/a — proposes calibration, resolution, specificity as measures (p. 26) |
| Evidence | Cites laboratory microworlds, simulators, field studies (pp. 16-17) |

## Findings

| Finding | Value or detail |
|---------|-----------------|
| Trust is an attitude, reliance a behavior | Belief-attitude-intention-behavior chain; other constraints (time, effort, workload) intervene (pp. 4-5) |
| Formal definition of trust | "the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and vulnerability" (p. 5) |
| Appropriateness decomposed | Calibration (overtrust/distrust), resolution, functional and temporal specificity (pp. 6-7) |
| Trust dynamics | Closed loop, inertia, nonlinearity; first-order dynamics fit 60%-86% of reliance variance (pp. 20-21) |
| Negativity and primacy asymmetry | Worst behaviour conditions trust; low initial reliability keeps trust low; fault predictability matters as much as magnitude (p. 23) |
| Self-confidence interaction | High self-confidence plus low trust tilts to manual control (p. 21); system errors cost more trust from high-self-confidence users (p. 22) |
| Complacency cycle | Greater trust → less vigilant monitoring → greater trust; reliable automation under multitask load undermines failure detection (p. 22) |
| Adaptive automation precedent | Brief periodic return of manual control (10 min) substantially improved later automation-failure detection (p. 22) |
| Responsibility asymmetry | In human-automation pairs the ultimate responsibility is perceived to lie with the operator; trust predicts delegation to automation more strongly than to humans (p. 17) |

## Quotes

- "Design for appropriate trust, not greater trust." (p. 25)
- "Trust influences reliance on automation; however, it does not determine reliance." (p. 27)
- "Excessive trust and a cycle of greater trust leading to less vigilant monitoring and greater trust may explain why monitoring of automation in a multitask environment is imperfect." (p. 22)
- Trust guides reliance "when the complexity of the automation makes a complete understanding impractical" (p. 3)

## Limitations and threats

- Authors' own: findings on context, culture and individual differences are thin ("very little research", p. 9); design guidance explicitly "tentative" (p. 25); affect-and-interface research gap (p. 25).
- Not admitted: pre-LLM scope — automation here is a per-watchable supervisory controller, not an advice generator for open-ended tasks; reliance modeled near-binary while LLM recommendation review is graded; no participants, so effect sizes must be sourced from the underlying studies themselves. This is the opening: an LLM recommendation is performance-invisible (the user cannot see why the code fails), so purpose- and process-level trust must be manufactured by the interface — exactly the fragile kind their own analysis predicts.

## Takeaway

The chapter cites Lee and See for three load-bearing moves: reliance (not trust) as the
behaviour to measure; appropriateness as calibration, not maximization; and verification
effort as a classical cost term already inside the trust-reliance loop — plus the
adaptive-automation precedent that periodically handing work back to the human improves
later error detection.

## Snowball

- Backward: Parasuraman & Riley (1997); Lee & Moray (1992; 1994); Muir & Moray (1996); Lewandowsky et al. (2000); Meyer (2001); Dzindolet et al. (2002); Parasuraman, Mouloua & Molloy (1996).
- Forward: to run through OpenAlex citing list (9827 — filter for post-2020 LLM-adaptation work).
