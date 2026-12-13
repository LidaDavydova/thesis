# PoursabziSangdeh2021

| Field | Value |
|-------|-------|
| Key | PoursabziSangdeh2021 |
| Authors | Poursabzi-Sangdeh, Goldstein, Hofman, Vaughan, Wallach (Microsoft Research) |
| Venue | CHI 2021 (arXiv 1802.07810v5) |
| Rank | Q1 (CCF-A conference) |
| Citations | 1153 (OpenAlex, 2026-12-12) |
| Section | Trust, reliance, calibration section (also used in the explanations subsection) |
| Tier | Tier 1 — full summary |

## Contribution

Operationalises interpretability as experimentally manipulable factors (number of features, transparency) measured on three human outcomes — simulation, following, error detection — and shows with four pre-registered high-powered MTurk experiments (four experiments, N per study on pp. 10, 16, 18, 22) that better simulability does NOT translate into better reliance behaviour: clear models were not followed more when beneficial, and were worse at letting users catch the model's sizable mistakes, apparently through information overload; a simple outlier-focus message removes the deficit (pp. 23-24).

## Relevance to this thesis

| Dimension | Score | Reason |
|-----------|-------|--------|
| Construct match (reliance/calibration) | 3 | Following and stated confidence measured; confidence-behaviour divergence is a caution for RQ3 self-report measures |
| Verification as cost | 3 | Error detection under information load; recommends hiding internals until requested and alerting on outliers — precedents for gating evidence availability rather than forcing it |
| Code/LLM context | 0 | Real-estate regression task |
| Experimental method | 5 | Four pre-registered, high-powered, mixed-effects studies — method gold standard for this literature |
| Education relevance | 0 | None |

**Total: 11/20 — Verdict: HIGH.** Serves RQ1/RQ2 warrant: oversight does not come free from understanding; verification must be triggered per item (where the model errs), and self-reported confidence must not be equated with reliance behaviour.

## Method and validation

| Aspect | Detail |
|--------|--------|
| Type | Four pre-registered between-subject online experiments (MTurk, psiTurk) (p. 10) |
| Validation | Models constrained to identical predictions (pp. 3-4), explaining 82% of price variance (p. 11); mixed-effects models; pre-registered hypotheses and contrasts |
| Subjects | (N = 1,250 p. 10; 750 p. 16; 1,000 p. 18; 800 p. 22), lay US adults |
| Metrics | Simulation error; deviation from model prediction; weight of advice (Ex3); signed correction on overpriced outlier apartments; 5-point stated-confidence scales (Ex1/Ex2) (p. 11) |
| Evidence | H1 simulability clear-2 huge advantage; H2 following null everywhere; H3 correction worse under clear models on the extreme outlier; Ex4 outlier-focus message cancels the clear-model deficit |

## Findings

| Finding | Value or detail with page cites |
|---------|--------------------------------|
| Clear two-feature model much easier to simulate | largest pairwise simulation gap $129k (p. 24) |
| Interpretable presentation does not increase following | deviation and weight-of-advice contrasts null across studies (pp. 13, 16, 20) |
| Clear models HURT detection/correction of the model's large mistakes | transparency effect significant on the 1-bed-3-bath outlier apartments in Ex1 and Ex2 (pp. 14, 16-17) |
| Outlier-focus message restores correction and equalises conditions | H11 (focus) and H12 (transparency without focus) significant in Ex4; H13 null — clear-model users correct no better than black-box (pp. 23-24) |
| Stated confidence rose with clear model but behaviour did not follow | +.25 on a five-point scale contrast, behaviour null (pp. 14, 17) |
| Model helps on typical items, harms on the item where it errs | model-users beat no-model on typical apartments but lost to them on the error apartment (p. 15) |
| "Human Expert" label followed no more than black-box once experience accumulated | Ex3 (p. 20) |
| Clear eight-feature condition had the worst final prediction errors | post-hoc Ex1 (p. 24) |

## Quotes

- "What is or is not interpretable must be defined by people's behavior, not by what appeals to intuition" (p. 3)
- "these counterintuitive findings emphasize the importance of testing over intuition when developing interpretable models" (p. 1)
- "it may be detrimental to expose model internals by default, as doing so might cause people to experience information overload. Instead, model internals could be hidden until the person using the model requests to see them" (p. 26)

## Limitations and threats

Authors admit (pp. 24-25): laypeople only; linear regression only; one familiar domain; equal-prediction constraint; broken-leg information asymmetry; anchoring on simulations in Ex1-2 (pp. 5, 21). Generalisation to code, LLMs and expert users is open.

Not admitted: the overload account is inferred, not process-measured (they note no cognitive-process measures, p. 7); the two unusual apartments are synthetic extreme outliers, so the correction effect may not scale to subtler model errors; stated-confidence items serve double duty without calibration analysis. This is the opening: the paper shows DETAIL can impair oversight but offers no policy deciding WHEN to show what — exactly the gap a confidence-gated verification policy fills, with execution (not presentation) as the detail that cannot overload.

## Takeaway

Understanding delivered as information can backfire; oversight must be allocated to the items where the model actually errs, and evidence can be gated on request without loss — three of the pillars under the adaptive arm.

## Snowball

Backward (check against bib before citing): Lage et al. 2019 HCOMP (simulatability); Logg et al. 2019 (weight of advice, algorithm appreciation); Dietvorst et al. 2015 (algorithm aversion); Kim, Reinecke, Hullman 2017 (ask-predictions-first); Dawes Faust Meehl 1989. Forward: not run yet (OpenAlex citing list).
