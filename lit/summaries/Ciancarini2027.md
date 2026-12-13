# Who is in charge? Coordination and governance in agentic software engineering

| Field | Value |
|---|---|
| Key | `Ciancarini2027` |
| Authors | Ciancarini, P. |
| Venue | Journal of Logical and Algebraic Methods in Programming, 152 (2027) 101192 |
| Rank | Q1/Q2 (Scimago-listed Elsevier journal; not re-checked) |
| Citations | 2 (OpenAlex, 2026-12-11; online 2026-10-07) |
| Section | 2.6 |
| Tier | 1 |

## Contribution

Names coordination — not capability — as the central engineering problem of agentic software engineering, and proposes a concrete abstraction for it: a runtime coordination contract C = ⟨roles, task scopes, I/O schemas, escalation predicates, audit obligations⟩, positioned as the runtime analogue of multiparty session types ("governability-through-monitoring" instead of "correctness-by-construction"). Grounds it in the AOSE→ASE lineage and a worked multi-agent code-review scenario.

## Relevance

| Construct match | Verification-as-cost | Code/LLM context | Experimental method | Education relevance | Total |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 2 | 3 | 5 | 1 | 0 | /20 |

**Verdict:** HIGH

Gives the thesis's escalation-rule specification (O1) and its coordination section their governance vocabulary — escalation predicate, staged policy, governed handoff, risk-stratified selective oversight — plus a quotable systems-level statement of the verification bottleneck (p. 9) that motivates allocating, not maximizing, verification effort (RQ2). It serves the framing, not the evidence: no experiment to compare against.

## Method and validation

- **Type:** framework / position paper
- **Validation:** none — worked scenario and conceptual analysis; two "observations" explicitly not theorems (p. 8)
- **Subjects or dataset:** none; empirical claims (84%/40%/30% adoption figures, p. 2) quoted from industry surveys
- **Metrics:** n/a; proposes what future benchmarks should record (scope respect, escalation triggers, approval points, p. 11)
- **Evidence:** definitional coherence with the coordination-language tradition (KLAIM, session types); the scenario is illustrative fiction

## Findings

| Finding | Value or detail |
|---|---|
| Coordination ≠ conversation | natural language is the medium; enforceable responsibility, scope, escalation and audit must be added on top (pp. 2, 4) |
| Hallucination is systemic, not incidental | a well-calibrated LM assigns non-zero probability to unsupported combinations; fluent output carries no internal signal separating verified reasoning from plausible interpolation (p. 4) |
| Escalation is first-class | predicates over pipeline state (incl. confidence below a contractually defined threshold) with staged policies validator → stronger model → human oversight (p. 7) |
| Verification burden lands downstream | faster generation without faster validation means vague specs yield "large volumes of wrong but syntactically plausible code, quickly and silently"; humans inherit the verification burden (p. 9) |
| Selective oversight is mandatory | humans cannot review everything: governance must be risk-stratified, contract defines the boundary (p. 10) |
| Accountability survives substitution | roles, not agents, hold authority and audit obligations; EU AI Act keeps responsibility with the organization (pp. 6, 10) |

## Quotes

> "Conversation, however, is not coordination. Fluency is not governance." (p. 2)

> "A vague specification that would previously have produced a limited amount of incorrect code can now produce large volumes of wrong but syntactically plausible code, quickly and silently. The verification burden then falls on human reviewers downstream." (p. 9)

> "Escalation is therefore not necessarily a failure; it is a governed handoff." (p. 7)

> "humans cannot review every agent action at scale. Governance must therefore be risk-stratified: routine, low-impact actions may proceed autonomously, while high-impact or ambiguous decisions are escalated." (p. 10)

## Limitations and threats

Admitted: semiformal only; no contract language, no implementation, no evaluation — all declared open problems. Not admitted: the paper asserts empirical urgency (adoption statistics) while offering no measurement of what contracts actually prevent; the code-review scenario numbers are invented; the human in the model is an oversight role in a pipeline, not a student or developer making per-trial decisions — which is exactly the gap this thesis fills: Ciancarini specifies when the *system* should escalate, but nothing is known about whether *humans* accept, time, or fund the escalated verification step (RQ2/RQ3).

## Takeaway

Adopt the escalation vocabulary and the "verification burden falls downstream" argument for §2.6 and §1; position the thesis's confidence-gated rule as the human-facing completion of his coordination contract — the contract says when to escalate; the thesis measures what happens when a human is the escalation target.

## Snowball

**Backward:** Turpin2023 (unfaithful CoT), Tran2025 (multi-agent LLM coordination survey), Otoum2026 (ASE systematic review), Alenezi2026 (rethinking SE for agentic AI), Lima2026 (metrics catalogue) — chase by DOI; reference list truncated in conversion.
**Forward:** 2 OpenAlex citations as of 2026-12-11, not yet inspected
