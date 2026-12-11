# LeeSee2004 — reading notes (page-tagged)

Read 2026-12-11 from `lit/converted/LeeSee2004.md` (converter markers pp. 1-31; journal pp. 50-80; pp. 28-31 = references).
Quotes use CONVERTER page numbers (markers `<!-- page N -->`), not journal pages.

## Scope and definitions

- p.1 — Review integrating human-automation trust research; misuse = relying inappropriately, disuse = rejecting capable automation (Parasuraman & Riley 1997 lineage). Reliance treated as roughly binary for tractability, authors note it is "often a more graded process" (p. 1).
- p.2 — Trust defined (first pass): "the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and vulnerability."
- p.4-5 — Ajzen-Fishbein chain: beliefs → attitudes → intentions → behavior; **trust is an attitude, reliance is a behavior**; trust "guides – but does not completely determine – reliance" (p. 2); intervening constraints: time to engage, effort — cites Kirlik (1993): operators may intend to use automation but not engage it when "the effort to engage the automation outweighs its benefits" (p. 5). Self-confidence explicitly listed among factors that can be confused with trust's effect (p. 4).
- p.5 — Formal definition: "the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and vulnerability."

## Appropriate trust — the calibration vocabulary

- p.6 — **Calibration**: correspondence between trust and actual capability; overtrust (trust > capability → misuse) vs distrust (trust < capability → disuse). **Resolution**: how finely trust differentiates capability levels. **Specificity**: functional (per component/mode) and temporal (moment-to-moment vs long-term). Figure 2 p. 6.
- p.7 — "Good calibration, high resolution, and high specificity of trust can mitigate misuse and disuse."

## Bases of trust

- p.10 — Lee & Moray (1992) three bases: **performance** (what: reliability, predictability), **process** (how: algorithms, understandability ≈ Sheridan's), **purpose** (why: designer intent, use within intent).
- p.12 — Inferences between bases: performance observations support process inferences, etc.; inconsistency between inferences and observations undermines trust; trust based on understanding motives is less fragile than trust based only on reliability (Rempel et al. 1985).
- p.13-16 — Three assimilation processes: analytic (rational expected-value), analogical (category/rule-based; fragile in abnormal situations), affective (core influence; somatic markers, Damasio line).

## Generalizing people-trust to automation-trust

- p.17 — Automation lacks intentionality; no symmetry of social exchange. Lewandowsky et al. (2000): trust more strongly related to delegation decision to AUTOMATION than to (believed) human; perceived ultimate responsibility stays with the operator.
- p.18 — Trust in automation can develop in reverse order vs interpersonal: purpose first (description of intended use creates high initial purpose-level trust), performance later (Muir & Moray 1996) — relevant to LLM recommendations presented with fluent confident purpose-framing.

## Dynamics

- p.18-20 — Closed loop: not trusted → not used → no observations → trust cannot grow; highly trusted automation monitored less, so trust keeps growing despite occasional faults. Observability differs by automation type (action-implementation hardest to observe after disuse). Reliance-compliance distinction (Meyer 2001): compliance-oriented aids → more caution.
- p.20-21 — Nonlinear cascades; full-auto or full-manual attractors; inertia; first-order differential equation fits trust dynamics, accounting for 60%-86% of variance in reliance patterns (Lee & Moray 1994); hysteresis and enhanced contrast proposed as dynamical miscalibration types.
- p.23 — Negative events weigh more than positive ("conditioned by the worst behaviors", Muir & Moray 1996); initial low reliability → persistently lower trust (Fox & Boehm-Davis 1998); reliability cliff where trust drops fast estimated at 90%, 70%, 60% across studies — context dependent; predictability of a fault matters as much as its magnitude; trust declines specifically in the faulty controller (functional specificity).

## Trust × self-confidence (RQ3 relevant)

- p.22 — High self-confidence + low trust → manual control; low self-confidence → greater reliance on automation (Lee & Moray 1994). Navigation aid: system errors reduced trust/reliance MORE for high-self-confidence (familiar city) users (Kantowitz et al. 1997). Students vs pilots: students more self-confident, less willing to allocate to automation.
- p.22 — Complacency: highly reliable automation + multitask load → failure detection undermined (Parasuraman et al. 1993; replicated with experienced pilots 1994, infrequent faults 1996); "Excessive trust and a cycle of greater trust leading to less vigilant monitoring and greater trust may explain why monitoring of automation in a multitask environment is imperfect."
- p.22 — ADAPTIVE AUTOMATION precedent: periodically returning a monitoring task to the person (10 min manual) substantially improved subsequent detection of automation failures (Parasuraman, Mouloua, & Molloy 1996).
- p.22 — Eutactic monitoring (Moray 2003): monitoring effort balances cost of monitoring vs probability of failures; probabilistic matching — "it may be appropriate to rely on imperfect automation even though it will lead to some incorrect outcomes" (p. 22).

## Design guidance

- p.25 — "Design for appropriate trust, not for greater trust." Show past performance, reveal intermediate results (process), simplify algorithms, show purpose and range of applicability, train expected reliability; evaluate anthropomorphization carefully.
- p.25-26 — Trustworthy (performs well) vs trustable (conveys capability) trade-off: sometimes simpler-but-less-capable beats complex-but-untrustable.
- p.26 — Evaluate appropriateness via calibration, resolution, specificity.
- p.27 — Conclusion: boundary conditions of trust — situations "in which uncertainty and complexity make an exhaustive evaluation of options impractical".

## For this thesis

- Provides the measurement vocabulary of §2.2: calibration/resolution/specificity, misuse/disuse → maps onto over-/under-reliance on LLM recommendations.
- Verification-as-cost is ALREADY in the classical framework (Kirlik effort-benefit, eutactic monitoring) — the thesis's "verification effort" measure inherits this lineage rather than inventing it.
- Adaptive arm precedent (10-min manual control improves failure detection) — the closest classical analogue of confidence-gated verification availability.
- Self-confidence × trust interaction is the classical warrant for RQ3 stratification: the person's own confidence modulates how advice is weighed.
- Trust-guides-not-determines + responsibility-stays-with-human (Lewandowsky) → why the human remains the decision maker in the O1 escalation design.
- Limits: 2004 pre-LLM; automation = supervisory control, not advice on open tasks; no code; review, no new experiment (method 2).

## Snowball

Backward (candidates): Parasuraman & Riley 1997 (Human Factors, misuse/disuse), Lee & Moray 1992/1994 (trust dynamics), Muir & Moray 1996, Lewandowsky et al. 2000, Meyer 2001, Dzindolet et al. 2002 (utility framework), Parasuraman, Mouloua & Molloy 1996 (adaptive automation). Forward: to check via OpenAlex citations.
