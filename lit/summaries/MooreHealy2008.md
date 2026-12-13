# The Trouble with Overconfidence

| Field | Value |
|---|---|
| Key | `MooreHealy2008` |
| Authors | Moore, D. A., & Healy, P. J. |
| Venue | Psychological Review, 2008, 115(2), 502-517 |
| Rank | Q1 (Scimago journal ranking, not re-checked) |
| Citations | 3141 (OpenAlex, 2026-12-11) |
| Section | 2.2, also 2.5 |
| Tier | 1 |

## Contribution

Separated the three distinct phenomena the literature had fused under one label — overestimation, overplacement, overprecision — and showed they obey different, partly opposite laws: estimation and placement run in opposite directions with task difficulty (r = −.64 across tasks), while overprecision is the robust core that persists even with full feedback and financial incentives. An egocentric-regression account explains the estimation–placement trade-off and their inverse correlation; the authors state the theory has little to say about overprecision (pp. 5, 11).

## Relevance

| Construct match | Verification-as-cost | Code/LLM context | Experimental method | Education relevance | Total |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 5 | 1 | 0 | 4 | 1 | /20 |

**Verdict:** HIGH

Gives §2.2/§2.5 the precise confidence vocabulary and the empirical base for RQ3's "confident-but-mistaken" stratum: overestimation concentrates on hard tasks (p. 8), overprecision survives feedback rounds (pp. 8-9), so per-item self-confidence is systematically distorted exactly where verification is needed — the argument for gating on confidence while verifying independently (RQ1/RQ2).

## Method and validation

- **Type:** experiment (within-subject, incentivized)
- **Validation:** 82 university students, 18 rounds × 10-item trivia quizzes, 6 topics × 3 difficulty levels; full subjective probability distributions elicited with a quadratic scoring rule
- **Subjects or dataset:** 82 participants (~$20 pay, 90 min); prior/interim/posterior/resolution phases per round; self and "randomly selected previous participant" (RSPP) targets
- **Metrics:** estimation error (self estimate − actual), placement error ((self − peer estimate) corrected for the actual performance difference), 90%-interval hit rate and width; correlations across 18 tasks
- **Evidence:** large systematic effects with strong Fs (difficulty manipulation F(2,162)=781; overprecision binomial p≈6 per million); precision-moderation correlations .27–.47 all p<.001

## Findings

| Finding | Value or detail |
|---|---|
| Overestimation asymmetry by difficulty | easy −0.22 (underestimate), hard +0.79 (overestimate), medium 0.01 (p. 8) |
| Overplacement reversed | easy +0.48, hard −1.36 (underplacement), medium 0.04 (pp. 8-9) |
| Estimation/placement anti-correlation | r(18) = −.64, p = .004 across tasks (p. 9) |
| Overprecision | 90% intervals (mean width 3.11 scores, avg confidence 90.5%) hit truth only 73.1% of the time; across all difficulties, rounds, phases, self and RSPP (p. 9) |
| Feedback shrinks but does not remove it | hit rate 55.1% prior → 85.6% interim, 84.4% posterior — still below 90% (p. 9); no learning across 6 blocks (p. 8) |
| Precision moderates the regressions | interval width ↔ underestimation on easy r=.45, ↔ overestimation on hard r=.47 (p. 10) |
| Updating is egocentric | prior→interim update self 3.43 vs others 2.63, F(1,81)=98.23; RSPP estimates regressed to own score and task ease (pp. 10-11) |

## Quotes

> "On difficult tasks, people overestimate their actual performances but also mistakenly believe that they are worse than others; on easy tasks, people underestimate their actual performances but mistakenly believe they are better than others." (p. 1)

> "Measured this way, confidence exceeded accuracy across all quiz difficulties, all rounds, all phases, and for both self and RSPP." (p. 9)

> "Our theory implies that we ought to be pessimistic regarding the possibility that feedback or experience could overcome any of these biases." (p. 6)

> "The three different types of overconfidence are conceptually and empirically distinct." (p. 13)

## Limitations and threats

Authors admit: data "illustrative, not definitive"; theory excludes motivational effects and individual differences (they found none significant); the theory describes overprecision but does not explain it. They do not admit: the whole design is trivia quizzes — a proxy-knowledge domain with stable priors; performance feedback is immediate and unambiguous. Real verification settings differ (opaque solutions, delayed feedback), which is precisely where this thesis runs its study — the bias direction may transfer, its magnitude need not. The item-confidence paradigm they criticize (p. 2) is also the thesis's measurement instrument: the per-trial confidence rating conflates overestimation with overprecision, so the thesis must state which construct its gate acts on.

## Takeaway

Adopt the taxonomy and the difficulty-asymmetry argument verbatim in §2.2/§2.5: cite that self-confidence is overprecise even under incentives and full feedback, and that overestimation concentrates on hard items — but state the thesis's confidence measure as a *behavioral trigger*, not a calibrated probability.

## Snowball

**Backward:** Larrick & Soll (1993) on regression-based comparison; Plous (1986)/Fischhoff & Beyth precision-interval line; Vallone, Griffin, Lin, Ross (1990) on optimistic predictions — worth chasing for the §2.2 calibration lineage.
**Forward:** not yet checked
