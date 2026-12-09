# Rise breaks: what, known at the previous close, comes before the losing days of 001-01 and 018-05? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: readings of
finished records and daily closes; no backtest, no model call, nothing in `trading-bot/` changed, no component built.
Script and small outputs: `rise_breaks/`, run with a venv made from `trading-bot/requirements.txt`, on branch
`measure-rise-breaks` (from `ccr-6624e33e-aakrpv`).

## Why (the business question)
`runs/WORST_FALLS_RUN.md` (branch `measure-worst-falls`) found two strategies of the live portfolio
(`trading-bot/portfolios/v8_24coins/portfolio.json`) among the top 4 losers in 13 and 12 of 13 falls, each losing about
twice its share of the positions:
- **A** = `paying_rerun_run__001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d`
  (001-01.a1.c1, daily: a high RSI, the rise continues);
- **B** = `paying_rerun_run__018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h`
  (018-05.b1, hourly: a plunge in an uptrend rebounds).
Both bet that a rise goes on; they lose when it breaks. The coin's regime, the market's regime and the forecast's size
did not mark the losses. The operator's lever: a **component of a strategy**, a measure computed at each bar from data
up to that bar's close, that lowers the forecast (and so the position) when its condition holds; no hard-coded rule. The
judge: the portfolio's Calmar (yearly return ÷ deepest fall), with and without.

**The question: what, known at the previous close, comes before these two strategies' losing days, so that a
component lowering their forecast would have cut the losses more than the gains?**

## The words (fixed before measuring)
- **A strategy's day:** a coin-day of its common record on the live file's coins (the coin-days the live portfolio
  reads, `Book` of `worst_falls.py`, copied here: the records found by `live_preparation/coin_choice/helper/backtest.py`
  `record_sources`), on which it **held a position** at the previous close or traded during the day (its return that
  day is not 0, or its position at the previous close is not 0). Its **return that day**: the record's return from the
  previous close to the day's close, net of the engine's costs (`ret`). For B (hourly), the day is the 24 hourly bars
  of a UTC day; its return includes the hours it opened and closed inside the day.
- **A losing day:** its return that day < 0. **The worst 10 %:** its days whose return is below the 10th percentile of
  its own days' returns over all years (one cutoff per strategy; reported, not used to choose).
- **The previous close:** the close of the daily bar of day d-1 (Kraken daily bars are labelled by their open, 00:00
  UTC, and close at 23:59:59 UTC; the record's day d return runs from that close to the close of bar d). Every condition
  below reads daily closes of bars up to d-1 only.
- **The first half / the second half:** days 2016-01-01 to 2021-12-31 / 2022-01-01 to the last day (2026-08-31).

## The candidate conditions (fixed before any number is read; one window per notion, the standard one)
Each is a measure at the previous close. **One rule makes a measure a condition:** it **holds** when the measure is in
its extreme fifth in the direction the notion names (the direction written below, before reading), the cutoff being
the 20th or 80th percentile of the measure **over that strategy's days of the first half**; the cutoff is then fixed
and read unchanged on the second half. So each condition holds on one fifth of a strategy's first-half days by
construction.

| # | Notion | Measure at the previous close | Holds when (direction) |
|---|---|---|---|
| 1 | the coin's fall from its recent high | 1 - close ÷ the highest close of the last 20 days | high (top fifth) |
| 2 | the coin's last few days | the coin's 3-day return (close d-1 ÷ close d-4 - 1) | low (bottom fifth) |
| 3 | the coin's stretch (how far the rise has gone) | the coin's 20-day return | high (top fifth) |
| 4 | the coin's swing rising against its recent level | std of daily returns over 10 days ÷ std over 60 days | high (top fifth) |
| 5 | the market's last few days | the mean over the live file's coins (those with a close) of their 3-day returns | low (bottom fifth) |
| 6 | the share of coins falling | the share of the live file's coins (with a close) whose day d-1 return < 0 | high (top fifth) |
| 7 | BTC's last few days | BTC's 3-day return | low (bottom fifth) |
| 8 | the strategy's own recent losses | the strategy's mean return per coin-day over its days in the last 5 calendar days (d-5 to d-1), all coins; none held = 0 | low (bottom fifth) |
| 9 | the position's age | the number of consecutive previous daily closes, up to d-1, at which the strategy held a position on the coin with the same sign | high (top fifth) |

(A condition whose measure is missing on a day, e.g. fewer than 60 closes, does not hold that day.)
Why these can't leak: each reads closes of bars up to d-1 and the strategy's returns up to day d-1; the cutoffs are
fixed on the first half, then read unchanged.

## How a condition is judged (fixed before reading)
- **On the first half, per strategy and condition:** the mean return per day when it holds and when it does not, the
  difference (holds - not), its t, and the share of losing days and of worst-10 % days in each. **The t is clustered by
  calendar day** (a strategy's coins move together on a day: the days are the independent units, not the coin-days).
- **The choice rule (stated in advance):** per strategy, keep the conditions whose difference is negative with t ≤ -2
  on the first half, and of those the 2 with the lowest t (at most 2). None passes: no condition is chosen for that
  strategy.
- **On the second half, unchanged:** a chosen condition **carries over** when its difference is still negative with
  clustered t ≤ -2. (All 9 conditions are reported on both halves, as reading; only the chosen ones are judged.)
- **The effect on the portfolio:** for a strategy's chosen conditions, its position is scaled by **one half** on the
  days when at least one holds (one fixed scale, by rule, not tuned): its part of each coin-day (weighted return, and
  its traded share) times 0.5. **The cost of changing the scale is included:** when the scale changes between two days
  while the strategy holds a position at the previous close, the change |0.5 × position| is added to its traded share
  and charged as the live arithmetic charges every trade (engine cost added back, then the measured cost on the rounded
  trade). Everything else is the live portfolio's arithmetic unchanged (`worst_falls.py`'s `Book.parts`: the file's
  multipliers, units at 538 USD, after measured costs). Reported against no change, on the second half and on all
  years: yearly return, worst fall, **Calmar**; and the worst fall at the factors (factors 2 and 3, `sizing.factors`, as
  the file's `sizing_source` measured it: the common records' coins) with the size it gives (40 % ÷ (2 × that fall),
  `common/sizing.md`). Each strategy alone, then both together.

## Expected outcomes (written before the numbers)
| # | Outcome | Shown by |
|---|---|---|
| (1) A precursor exists | for at least one strategy, a condition chosen on the first half carries over on the second (negative, clustered t ≤ -2), **and** halving on it raises the portfolio's Calmar on 2022-2026 by at least 5 % (relative) against no change |
| (2) None carries over | no condition chosen on the first half carries over (or none is chosen at all) | the losses are not foreseeable with these notions; the next aspect is named |
| (3) Mixed | anything else: carries over but Calmar on 2022-26 not up by 5 %; Calmar up without the separation; one strategy and not the other with conflicting signs |

**What we expect most (before the numbers): (2), leaning (3).** Topic 48 (point 1) found losers look like winners at
entry on any feature, and its point 5 that a loss does not foretell the next; `WORST_FALLS_RUN` found no regime marks
the losses. A condition of the market's last days (5, 6, 7) may separate on 2016-21 (the 2018 crash, many coins falling
together) and not on 2022-26; for a continuation strategy (A) the coin's fall from its high (1) could carry over, but
halving would cut its gains as much as its losses (Calmar about unchanged).

## What this cannot show (written before)
- **Few falls:** the losing days are many (thousands of coin-days), but they cluster into few market episodes; the t is
  clustered by day, not by episode, so it still overstates the evidence.
- **The two strategies' days overlap** (both long, often on the same coins and days); conditions are chosen per
  strategy, and the combined effect is measured, not added.
- **One fixed scale (one half)**, read at the daily close; a real component would act at each bar of the strategy
  (hourly for B) and through its forecast, with the position volatility factor and the engine's own rounding.
- **Costs:** the cost of changing the scale is approximated as above (a scale change on a held position = a trade of
  half the position); the cap (3 × the account) and the safety stop are not in this arithmetic (as `expected_range.py`).
- The 9 notions, each at one window: a notion not on the list (funding, liquidations, volume, order books) is untested.
