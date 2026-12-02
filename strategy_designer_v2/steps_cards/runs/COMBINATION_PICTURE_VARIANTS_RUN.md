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
(to be filled after the measure)
