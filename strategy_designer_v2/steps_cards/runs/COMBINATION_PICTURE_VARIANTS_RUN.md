# Combination picture, variants: quality or breadth? (2026-12-02; written before the measure)

A picture: readings of finished records (v7's 122 candidates' common records, the coins' daily files). No backtest, no
model call; the workflow's code and cards untouched; nothing written in `orchestration/combine/portfolios/` or
`orchestration/portfolio_analysis/`. The variants are built in memory with the workflow's own functions (`update.cells`,
`combine.choose` / `combine.related_on` with the bar changed, `update.measure`, `analyse_portfolio.analyse`), as
`runs/portfolio_rules_quick/rules.py` did. Script and small outputs: `topics/57_review/combination_picture/variants/`.

## Purpose (the operator's question, 2026-12-02)
**What makes a combination of strategies work: quality (only proven strategies) and/or breadth (more strategies side by
side)?** Baseline: the published v7 (122 candidates, 19 kept). Two other sessions read crowding per box and each
strategy removed one at a time: not done here.

## The variants, in business words, then the code
| Name | Admission (who may enter) | Breadth (who enters among the admitted) | Weights |
|---|---|---|---|
| **v7** | today: a register book that pays on its own run, with a common record, earning on average in its boxes on the 25 coins (rule 2) | today: rule 4, a strategy stays out when it moves with one already in (correlation 0.6 or more on the days of a box they share) | rule 5: 1 over the strategies in its most crowded box |
| **A** | **strict**: today's, and also confirmed (step 5) and profitable enough (step 6) on its own common record (the 25 coins) | today | rule 5 |
| **B1** | today | **relaxed-0.8**: rule 4's bar 0.8 (only near-copies stay out) | rule 5 |
| **B2** | today | **relaxed-off**: rule 4 not applied: every admitted strategy enters | rule 5 |
| **C1** | strict | relaxed-0.8 | rule 5 |
| **C2** | strict | relaxed-off | rule 5 |
| **v7-risk** | today | today | **risk-weighted**: each strategy's weight in proportion to 1 over its own daily volatility (the standard deviation of its daily return on its common record, mean over coins, as rule 6 reads it), scaled so that the weights add up to rule 5's sum for the same strategies |
| **best-strict-risk** | strict | the best of A, C1, C2 by the return at a 20 % worst fall (named in the reading) | risk-weighted, as above |

Code: strict = `orchestration/common_record/<run>/<id>.json`, `step5.status == "confirmed"` and `step6.status ==
"profitable enough"`, applied to the candidate list before `combine.choose` (rule 2 unchanged after it). Relaxed = the
bar `combine.RELATED` set to 0.8 in memory, or `related` returning always False. Rule 1 unchanged (10 %).

## The words
- **The whole backtest:** every calendar day of the portfolio, its 25 coins, 3,864 days, measured as `update.measure`
  does (rule 6: coin by coin the weighted sum, then the mean over the coins that day, a coin counting on a day when at
  least one strategy has a return there, in a position or not).
- **A covered coin-day:** a coin and a day on which at least one of the variant's strategies has money in a position on
  that coin. In the records, the row of day d carries the return from the close of d-1 to the close of d, earned by the
  position held at the close of d-1: so a coin-day is covered when a strategy held a position at the previous day's
  close (the same reading as the analysis's contributions, `analyse_portfolio.contributions`, `prev_position`).
- **Measures on covered coin-days only:** the same rule 6, the mean over that day's covered coins only; a day with no
  covered coin is left out. It answers "what does the money earn when it is at work?".
- **The coverage map:** the share of the portfolio's coin-days that are covered, by box (the coin's regime at the
  previous close, read by `boxes.day_regimes`, the one reader, through `analyse_portfolio.prev_regime`; unknown regime
  its own row) and by window; and holding's return (the coin's close to close) on the uncovered coin-days.
- **A falling-market window:** a window where holding the coins returns below -10 % (`periods.csv`'s holding return).
- **Weak window:** `analyse_portfolio`'s rule (step 6's Sharpe and Calmar bars read on the window).

## Expected outcomes (written before any number)
| # | Outcome | What it would mean |
|---|---|---|
| E1 | Strict admission passes most of the 122 (about 70-90) and removes v7's two unconfirmed strategies (077-01, 058-02.b1.g1.b2.b1); A's return at a 20 % fall within 5 points of v7's | quality, as step 5 and 6 read on the 25 coins, adds little: v7's choice is already mostly proven strategies |
| E2 | B1 and B2 keep many more strategies (40 and 100+), raise the weights' sum little (rule 5 divides by the crowd), and show more weak windows and a lower return in the falling windows, as the quick calculation's bars 0.7 and 0.8 did | breadth by itself adds similar longs and dilutes the strategies that earn when the market falls |
| E2' | (the alternative) B1 or B2 raises the return at a 20 % fall at an equal or lower worst fall | breadth pays: rule 4 throws away useful diversification |
| E3 | Coverage: much less than all coin-days covered (I guess 40-70 %), most uncovered coin-days in falling and unknown regimes; holding's return on uncovered coin-days negative on average | the portfolio's high Sharpe on the whole backtest is partly from sitting out (cash on bad days); its "at work" Sharpe lower |
| E4 | Risk weighting lowers the worst fall and raises the return at a 20 % fall slightly (both under 10 points of change) | weights matter less than who is in |
| E5 | Most differences between variants are inside the noise: no variant beats v7 in more than 20 of the 32 windows | no rule change can be called better on this data alone |

## Caution (stated before the result)
Every variant tried on the same data raises the chance of choosing a rule that fits only the past. A winner here is a
candidate rule, not a rule: it must be confirmed on data it was not chosen on (next steps A22) first. The reading says,
for each variant, in how many of the 32 windows it beats v7.

## Reading
Files: `topics/57_review/combination_picture/variants/` (`variants.py`, `equal_risk.py`; `results.json`, `windows.csv`,
`equal_risk.csv`, `coverage_box.csv`, `coverage_window.csv`, `contributions_box.csv`). v7 is rebuilt in memory with the
same 19 strategies and weights as the published one (checked by the script), and the same measures.

### Admission: how many of the 122 pass strict
| Step 5 / step 6 on the common record | Candidates |
|---|---|
| confirmed / profitable enough (**strict passes**) | **84** |
| confirmed / not profitable enough | 17 |
| inconclusive / profitable enough | 8 |
| inconclusive / not profitable enough | 11 |
| no effect / not profitable enough | 2 |
No candidate lacks either answer. **12 of v7's 19 fail strict, not 2**: 077-01 (weight 0.33) and 031-02...d2 are
inconclusive; 058-02.b1.g1.b2.b1 has no effect; 005-02 is inconclusive and not profitable; **8 are confirmed but not
profitable enough**, among them v7's two largest shorts, 026-04 (0.17) and 074-01 (0.17). A keeps 7 of v7's strategies and
adds 2 (077-01.b1, 0.50; 031-01.g1.d1, 0.14).

### (1) The whole backtest (25 coins, 3,864 days)
| Variant | Kept | Weights' sum | Sharpe | Yearly | Worst fall | Calmar | Yearly at a 20 % fall | Weak windows |
|---|---|---|---|---|---|---|---|---|
| v7 | 19 | 1.96 | 2.07 | +18.4 % | 7.2 % | 2.56 | +60.8 % | 7 |
| A strict | 9 | 1.64 | 2.09 | +26.6 % | 8.6 % | 3.09 | +73.5 % | 9 |
| B1 relaxed-0.8 | 45 | 2.00 | 1.92 | +27.8 % | 11.3 % | 2.46 | +54.8 % | 10 |
| B2 relaxed-off | 119 | 2.04 | 1.86 | +38.7 % | 15.9 % | 2.44 | +50.9 % | 12 |
| C1 strict, 0.8 | 25 | 1.61 | 1.91 | +33.8 % | 13.5 % | 2.50 | +53.8 % | 12 |
| C2 strict, off | 84 | 1.57 | 1.81 | +43.6 % | 19.6 % | 2.23 | +44.7 % | 12 |
| v7 risk-weighted | 19 | 1.96 | 2.08 | +13.1 % | 4.9 % | 2.67 | +66.2 % | 6 |
| A risk-weighted (A is the best strict) | 9 | 1.64 | 2.20 | +19.1 % | 5.7 % | 3.33 | +83.3 % | 9 |

### (2) Only the covered coin-days
| Variant | Covered share of coin-days | Sharpe | Yearly at a 20 % fall | Holding's mean daily return: covered / uncovered coin-days |
|---|---|---|---|---|
| v7 | 94.3 % | 2.06 | +60.7 % | +0.153 % / -0.069 % |
| A strict | 89.0 % | 2.10 | +78.4 % | +0.166 % / -0.063 % |
| B1, B2, C1, C2 | 100.0 % (a few coin-days) | as (1) | as (1) | +0.141 % / - |
| v7 risk-weighted | 94.3 % | 2.08 | +66.9 % | as v7 |
| A risk-weighted | 89.0 % | 2.23 | +84.8 % | as A |
Coverage by box (v7; A in brackets): choppy agitated 94 % (86 %), choppy calm 98 % (98 %), falling agitated 95 % (87 %),
falling calm 91 % (83 %), rising agitated 97 % (95 %), rising calm 98 % (97 %), unknown regime 92 % (86 %); the unknown
regime is 24 % of all coin-days. By window: v7 81 % (w7) to 100 %; A 73 % (w7) to 98 %.
**Reading:** the portfolio is almost always at work, so (2) says the same as (1). The uncovered coin-days are few and
are bad days for the market (holding -0.07 % a day against +0.15 % on covered ones): sitting out helps a little, and
explains none of the Sharpe.

### Falling markets (14 of the 32 windows: holding below -10 %: w7 w8 w9 w12 w17 to w21, w23, w26, w28, w30, w31)
Each variant scaled to a 20 % worst fall (its own scale), then chained window by window (`equal_risk.csv`):
| Variant | Mean window return, falling / others | Windows below 0 | Weak windows that are falling windows | Windows beating v7 (of 32) | Chance of at least that many by luck (one-sided) |
|---|---|---|---|---|---|
| v7 | +3.6 % / +30.0 % | 4 | 6 of 7 | - | - |
| A strict | +1.5 % / +39.1 % | 8 | 9 of 9 | 20 | 0.11 |
| B1 relaxed-0.8 | -0.4 % / +31.3 % | 8 | 10 of 10 | 10 | 0.99 |
| B2 relaxed-off | -2.0 % / +31.1 % | 12 | 12 of 12 | 10 | 0.99 |
| C1 strict, 0.8 | -1.8 % / +32.4 % | 12 | 12 of 12 | 12 | 0.94 |
| C2 strict, off | -3.0 % / +28.6 % | 12 | 12 of 12 | 10 | 0.99 |
| v7 risk-weighted | +6.3 % / +30.1 % | 5 | 5 of 6 | 23 | 0.010 |
| A risk-weighted | +4.3 % / +40.7 % | 7 | 9 of 9 | 25 | 0.001 |

### Contributions by box and side (points of daily return summed; falling windows / others; `contributions_box.csv`)
| Box and side | v7 | A strict | B2 relaxed-off | v7 risk-weighted |
|---|---|---|---|---|
| falling calm short | +12.5 / -4.1 | +8.0 / -3.6 | +14.3 / -5.2 | +9.6 / -2.7 |
| falling calm long | -1.8 / +20.7 | -2.1 / +29.4 | -15.0 / +42.1 | +0.3 / +14.4 |
| choppy calm long | -2.4 / +20.8 | -3.3 / +29.9 | -7.5 / +37.5 | -0.9 / +16.4 |
| rising calm + rising agitated long | -3.3 / +65.8 | -4.8 / +99.5 | -8.9 / +151.3 | -1.5 / +44.1 |
| choppy agitated long | +2.6 / +12.8 | +3.1 / +22.4 | +1.5 / +26.0 | +2.7 / +8.3 |
| no box (unknown regime) | +7.6 / +55.1 | +3.8 / +77.1 | -6.0 / +137.5 | +7.5 / +35.6 |
| no position at the close | -5.8 / -0.5 | -2.5 / -0.4 | -4.1 / -2.7 | -5.1 / -2.0 |

### The expected outcomes, which happened
| # | Happened? | Evidence |
|---|---|---|
| E1 (strict costs little, removes the 2 unconfirmed) | **Partly wrong.** 84 pass, as expected; but 12 of v7's 19 fail, and A's return at a 20 % fall is +12.7 points, not within 5 | the admission table |
| E2 (breadth dilutes the falling windows) | **Happened**, in both admissions: each step of breadth lowers the return at a 20 % fall (60.8, 54.8, 50.9; strict: 73.5, 53.8, 44.7) and turns the falling windows negative | the tables above |
| E2' (breadth pays) | Did not happen | B1, B2 beat v7 in 10 windows of 32 |
| E3 (coverage 40-70 %, sitting out explains the Sharpe) | **Wrong**: 89 to 100 % covered; the at-work Sharpe equals the whole one | table (2) |
| E4 (risk weights: lower fall, a slightly higher return at 20 %) | Happened: fall 7.2 % to 4.9 %, +5.4 points (v7); +9.8 points (A) | table (1) |
| E5 (all inside the noise) | **Wrong for the risk weights**: v7 risk-weighted beats v7 in 23 windows, A risk-weighted in 25; right for strict (20) and for breadth (10 to 12, i.e. worse) | the windows table |

### The answer to the question, in plain words
- **Breadth, as the register offers it, hurts.** More strategies side by side means more longs that resemble each other:
  they earn more when the market rises and lose more when it falls (B2: falling calm long -15.0 points in falling
  windows against -1.8 in v7). At equal risk the portfolio earns less, and loses in 10 to 12 windows of 32 instead of 4.
  Rule 4 is doing useful work; the bar 0.6 is not too strict on this data.
- **Quality, as step 5 and step 6 read it alone, is two-sided.** It keeps fewer, stronger longs (A earns more in rising
  windows: +39.1 % against +30.0 %), but it throws out strategies that are not profitable alone yet pay when the market
  falls: v7's two shorts 026-04 and 074-01 are "not profitable enough" on their own, and they are much of what v7 earns
  in falling windows. A's falling windows: +1.5 % against +3.6 %; all 9 of its weak windows are falling windows. Its gain
  over v7 window by window (20 of 32) is within the noise (a 1 in 9 chance by luck).
- **What a combination needs is not "more" or "better alone" but "different when it matters"**: strategies that
  earn when the others lose (the falling-market shorts), sized by their risk. The one change that beats v7 beyond the
  noise keeps v7's strategies and only changes the weights (risk weights: 23 of 32 windows, a 1 in 100 chance by luck,
  the worst fall 4.9 %).

### Caution
Eight variants were tried on the same data: the best of them looks better than it is. Read as eight tries, a 1 in
100 chance (v7 risk-weighted) is at the edge; A risk-weighted (1 in 1,000) was chosen after seeing that A was the best
strict variant, so its number is flattered twice. Also, the 32 windows are not independent draws (the same strategies, a
common market), so the chances above are too kind. **Further bias in the risk weights:** each strategy's volatility is
read over the whole backtest, information a portfolio would not have had at its start; a rule would read it on the past
only (for example the volatility of each strategy's record before each window). No result here becomes a rule before it
is confirmed on data it was not chosen on (next steps A22).

## Step back
- **What it shows:** on this data, rule 4 (breadth limited) is right, and quality judged strategy by strategy is not the
  lever: a strategy's worth in the portfolio is what it adds when the others lose, which step 6 alone does not read. The
  weights are the lever that moved the result beyond the noise.
- **The one change a practitioner would make:** weight by risk, read on the past only (inverse of each strategy's
  trailing volatility, the weights' sum kept), keeping v7's admission and rule 4 unchanged, and test it once on data it
  was not chosen on (A22's frame), against v7. Not strict admission: it would drop the falling-market shorts.
- **Untested:** any variant on the unseen coins or later dates; risk weights read on the past only (the bias above);
  admission by "what it adds to the portfolio" (for example its return in the falling windows), an option for the
  operator, not built; a different bar inside strict admission (only 0.6, 0.8, off); the 24 % of coin-days in an unknown
  regime, which carry about a third of every variant's result (as the quick calculation saw), stay unexplained; the
  crowding by box and the one-at-a-time removals are the two other sessions' part.
