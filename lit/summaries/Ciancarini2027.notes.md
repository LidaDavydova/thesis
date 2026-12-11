# Ciancarini2027 — reading notes (page-tagged)

Read 2026-12-11 from `lit/converted/Ciancarini2027.md` (13 pp; body pp. 1-12, refs pp. 12-13; conversion truncates some long lines — reference list partly cut).

## Thesis of the paper

- p.1-2 — Position paper: the central challenge of agentic SE (ASE) is **coordination** — "deciding who does what, when, and under whose authority"; conversation is the medium but "Conversation, however, is not coordination. Fluency is not governance." (p. 2).
- p.2 — Empirical hooks: 84% of developers use/plan AI tools (Stack Overflow 2025); AI writes >40% of accepted code in Copilot projects; only ~30% of AI code accepted unmodified (GitHub Octoverse) — "accelerating code generation does not automatically accelerate validation" (p. 2).
- p.4 — Hallucination as systemic risk: "Any well-calibrated language model assigns non-zero probability to previously unseen combinations of words and facts. Plausible but unsupported output is therefore not merely an occasional implementation fault; it is a possibility that must be managed by the surrounding system" (p. 4); CoT explanations may be unfaithful [Turpin et al. 2023].
- p.12 — Four conclusions: autonomy increases coordination need; conversation is interface not solution; "who is in charge?" is a design question; goal is governability, not eliminating uncertainty.

## The proposed artifact: runtime coordination contract

- p.2, p.6-7 — Contract C = ⟨R, T, Σ, E, A⟩: Roles; Scope function T (disjoint unless declared); Schema assignment Σ; **Escalation predicates E** over observable pipeline state; Audit obligations A. Roles ≠ agents (substitution preserves accountability, p. 6).
- p.7 — E examples: conflicting outputs, schema violation, **"confidence below a contractually defined threshold"**, protected resource, safety-critical action; staged policy "validator → stronger model → human oversight"; "Escalation is therefore not necessarily a failure; it is a governed handoff." (p. 7)
- p.7-8 — Runtime conformance: trace of monitored role activations; monitor checks scope/schema/predicates; "governability-through-monitoring" vs session types' "correctness-by-construction" (static); Audit A has no session-type analog (Table 3, p. 8).
- p.8 — Two informal observations (role safety, escalation completeness) — NOT theorems; contract language is an open problem.

## Motivating scenario (code review)

- pp. 4-5 — Ungoverned multi-agent PR review: agents go out of scope, conflicting recommendations, no escalation, coordinator silence → PR blocked; with contract: scoped tasks, structured reports, aggregation, "Human review is required for changes to File 7" — same conversation, different structure.

## Implications (§5) — relevant to the thesis's verification-cost argument

- p.9 — Ambiguity force-multiplier: "A vague specification that would previously have produced a limited amount of incorrect code can now produce large volumes of wrong but syntactically plausible code, quickly and silently. The verification burden then falls on human reviewers downstream."
- p.10 — Testing: if code generation accelerates, verification is the bottleneck; generator and validator must be independent roles (closed-loop self-check is an external check with no check).
- p.10-11 — Code review "moves upward in value": agents take routine checks, humans keep judgment-intensive decisions; advisory findings vs blocking decisions must be distinguished.
- p.11 — Deployment governance: audit trails, permissions ("regardless of agent confidence"), rollback, **selective oversight**: "humans cannot review every agent action at scale. Governance must therefore be risk-stratified: routine, low-impact actions may proceed autonomously, while high-impact or ambiguous decisions are escalated. The coordination contract defines the boundary." EU AI Act: responsibility stays with the deploying organization.

## Research agenda (p. 11)

- Benchmarks must record coordination, not just final artifacts: scope respected, artifacts produced, conflicts resolved, "how often escalation was triggered, and whether human approval occurred at the appropriate points".
- Architecture-aware metrics; contract conformance verification; human-agent collaboration.

## For this thesis

- §2.6 anchor: gives the escalation-rule vocabulary (escalation predicate, staged policy, governed handoff, selective risk-stratified oversight) at the *system* level; the thesis's confidence-gated escalation is the *human*-facing counterpart — cite as the governance framing for O1 (escalation rule spec) and for the RQ2 claim that verification effort must be *allocated*, not maximized.
- "confidence below a contractually defined threshold" (p. 7) is a direct conceptual cousin of the thesis's confidence gate — note that there the confidence is the AGENT's, here the USER's.
- Verification-burden sentence (p. 9) — quotable motivation for §2.4/§1.
- Weaknesses: position paper, zero empirical validation; scenario numbers (73% coverage, 17 violations) are illustrative fiction, not data — never cite as evidence.

## Snowball

**Backward:** Turpin et al. 2023 (NeurIPS, unfaithful CoT); Tran et al. 2025 multi-agent LLM coordination survey (arXiv 2510.05174); Otoum & Elkhalili 2026 ASE systematic review (IEEE Access 14); Alenezi 2026 "Rethinking SE for agentic AI systems" (arXiv 2604.10599); Lima et al. 2026 metrics catalogue for LLM multi-agent SE frameworks (AGENT workshop @ ICSE); Honda/Yoshida/Carbone session types. Reference list partially truncated in conversion — chase by DOI.
**Forward:** new (online 2026-10-07), citations ≈ 0.
