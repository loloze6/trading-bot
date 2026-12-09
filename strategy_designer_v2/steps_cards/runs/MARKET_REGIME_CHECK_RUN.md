# Market regime check: does one state of the whole market hold the portfolio's drawdown? (2026-12-09)

(Written before the measure, the designer. The operator, 2026-12-09: "Go for the market regime check", after the step
back of topic 68: H3 corrected. The regime can only help reduce the drawdown if one regime holds it, and the coin's own
regime does not: in the weak windows the coins fell in every coin regime.)

## Purpose
Test one assumption, not search: **the portfolio's drawdown is a whole-market event, so a regime read on the whole
market, not on each coin, holds it.**

## The words (business definition first)
- **The market:** all the live portfolio's coins together, equal weight. Its daily return is the mean of the coins'
  close-to-close returns that day (a coin counts from its first day of data). Chained, it gives a market index.
- **The market regime:** the standard regime rule (`common/regime.md`, `common/regime.py`, `coin_regime`) applied to that
  index, as if the market were one coin. Its trend is rising, choppy or falling, its agitation calm or agitated, and it
  can be unknown. The same rule as a coin's: no new number.
- **When it is read:** at the previous close. A day's portfolio return is matched with the market regime at the close
  before it, the same convention as the coin regime in the portfolio analysis.
- **The portfolio:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json`, its daily return after measured
  costs at 538 USD (`runs/stage5_mock/expected_range.daily.csv.gz`), 2016-01-02 to 2026-08-31.
- **The drawdown:** the portfolio's falls from its running peak. "The deepest falls" are the 5 deepest peak-to-trough
  episodes; each one's days are those from the peak to the trough.
- **Why this cannot leak:** it reads past records after the fact; the market regime at a close uses closes up to it
  (the regime's own rule); nothing here is used by a strategy.

## What is measured (fixed before any number is read)
1. By market regime: the share of days, the portfolio's result (the sum of its daily returns, and per day), the
   market's own move (holding the coins, per day).
2. The 5 deepest falls: their dates and depth, and the share of their days in each market regime.
3. By year: the share of days in each market trend, to see whether 2022 and 2025-26 read as "falling" for the market.
4. Beside it, the same reading by the coins' own regimes is in `portfolio_analysis/v21/analysis.md`, section 4:
   the loss was spread over every box.

## Expected outcomes (one of)
1. **The market regime holds the drawdown:** at least 60 % of the deepest falls' days lie in one market state (or one
   market trend) that holds at most a third of all days, and the portfolio's result there is negative while it is
   positive elsewhere. Then the regime is the lever: the market regime goes into the judging and the targeting, and the
   first new kinds of idea are those that earn in that state.
2. **It does not:** the falls' days are spread over the market states in about their share of all days. Then the
   regime is not the lever, and the next step is the operator's variety test as it stands (topic 61's).
(The 60 % and a third are a reading guide fixed here, not a rule elsewhere.)

## Reading (the designer, 2026-12-09; `market_regime_check/result.json`, `market_regime_check.py`)
**Outcome 2: the market regime does not hold the drawdown.** The portfolio's result in a falling market is positive
(+5.8 bps a day over 1,326 days, 34 % of the days), so the rule's second condition fails. What the falls show:
- The deepest fall (2025-07-22 to 2026-05-17, -17.2 %, 296 days, the market -60 %) lies 66 % in market-falling days.
  The four next deepest (-12 % to -13 %) are 2- to 7-day crashes (2016-06, 2017-01, 2017-03, 2022-11) in a market
  reading choppy or rising: shocks, which a regime held 20 days cannot see in time. Together, 62 % of the fall days are
  in a falling market, against 34 % of all days: concentrated, but the long fall is one episode.
- **The decay is in the market's rising days, not its falling ones** (the portfolio's mean, bps a day; the market's in brackets):

| Market trend | 2016-2021 | 2022-2026 | Sharpe 2016-21 / 22-26 |
|---|---|---|---|
| rising | +16.1 (+78.9), 1,465 days | **+3.8 (-5.8)**, 482 days | 2.90 / **0.79** |
| choppy | +11.4 (+28.3), 264 days | +18.9 (+15.0), 327 days | 2.13 / 2.70 |
| falling | +9.7 (+13.6), 445 days | +3.9 (-0.4), 881 days | 2.46 / 1.25 |

  Since 2022, when the market reads "rising", the market went on to fall (-5.8 bps a day), and the portfolio lost in
  rising calm (-2.8) and rising agitated (-2.1). A rise no longer carried on: the rallies failed.
- By year, the market read falling 87 % of 2022 and 95 % of 2026 (to August); the portfolio made +3.1 % and +0.1 %.

**What it means for topic 68.** The regime is not the lever: the market regime, like the coins', does not hold the
loss. The evidence points back to the expiry (H1-H2): the portfolio's main source of return, trend (rises carry on,
`portfolio_analysis/v21`: trend +103.7 of +210.2 points), stopped paying where it used to pay most, in a rising market.
Next, by the run card's rule: the variety test (the operator's; topic 61's), aimed first at the kinds that do not bet on a
coin's own move carrying on.
