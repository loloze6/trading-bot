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

## Reading (2026-12-09, about 18:10 Paris; live file, 24 coins, 3,864 days 2016-01-02 to 2026-08-31, 538 USD)
Outputs in `rise_breaks/`: `result.json`, `conditions.csv` (all 9 conditions, both strategies, both halves),
`portfolio.csv`. Script: `rise_breaks/rise_breaks.py` (about 30 s; rerun twice, identical files).

**Check.** The portfolio's daily total reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864
days (largest difference 5e-10); the worst fall at the factors 21.38 %, size 0.9355, as the file.

**The days.** A: 25,557 coin-days in a position (8,932 in 2016-21, 16,625 in 2022-26), 55.6 % losing, mean +28.9 bps a
day then +16.1. B: 25,044 (8,375 / 16,669), 48.3 % losing, +26.8 then +11.9 bps.

**Outcome: (3) Mixed**, and in substance close to (2). One condition, chosen for A on 2016-21, still separates on
2022-26, but halving on it does not raise Calmar; for B no condition passes the choice rule.

**1. The choice on 2016-21 and its reading on 2022-26** (mean return per day when the condition holds minus when it
does not, bps; t clustered by day; the rule: negative with t ≤ -2, the 2 lowest t)
| Strategy | Chosen | 2016-21: difference, t | 2022-26: difference, t | Carries over? |
|---|---|---|---|---|
| A 001-01.a1.c1 | 1 the coin's fall from its 20-day high (top fifth) | -23.0, -2.48 | -18.7, -2.42 | **yes** |
| A | 2 the coin's 3-day return (bottom fifth) | -22.0, -2.27 | -11.4, -1.25 | no |
| B 018-05.b1 | none: all 9 differences are positive on 2016-21 (+7.5 to +49.1) | | | |

**2. The effect on the portfolio** (A's position halved on the days condition 1 or 2 holds: 26.6 % of its days; the
cost of each change of scale charged)
| | Yearly 2022-26 | Worst fall 2022-26 | **Calmar 2022-26** | Calmar all years | Worst fall at the factors | Size it gives |
|---|---|---|---|---|---|---|
| no change | 26.2 % | 17.2 % | **1.521** | 2.711 | 21.38 % | 0.936 |
| A halved | 26.0 % | 17.1 % | **1.517** | 2.695 | 21.44 % | 0.933 |
Calmar on 2022-26 -0.3 % (the guide asked +5 %); the worst fall at the factors does not move (slightly up). B halved =
no change (nothing chosen); A and B halved = A halved.

**3. Why the separation does not pay** (one check added after reading, to explain the table, not to choose): on the
days A's condition 1 holds, A's position is a quarter of its usual size (|position| 0.12 against 0.49-0.58) and its days
move 1-1.4 % against 3.6-4.0 %. These are days A is already winding down after the coin left its high: their mean is
about 0 (2022-26: -0.02 bps, sum -0.5 % against +26.8 % on the other days) and they hold 1-2 % of A's worst-10 % days
(against 12 % on the other days). Halving them cuts nothing that hurts.

**4. Where the worst days are** (all 9 conditions read; `conditions.csv`)
- The worst-10 % days sit where the **coin is stretched (3) or its swing is rising (4)**: about twice their share for
  both strategies, in both halves (A: 17-21 % of the days when those hold against 8-9 %; B: 14-17 % against 7-10 %).
  But the mean is **higher** there (A: +34 to +45 bps against +11 to +27; B: +43 to +53 against +4 to +23), so the
  big losing days come with bigger winning days: a bigger move both ways, as `WORST_FALLS_RUN` found for the
  forecast's size. Halving there would cut more gain than loss.
- **B flips between the halves** on the market conditions: after the market's 3 worst days (5) it made +66 bps a day
  in 2016-21 against +17 otherwise, and -15 against +19 in 2022-26; after a bad 5 days of its own (8), +44 against +22,
  then -4 against +18. The plunge-rebound paid after market sell-offs before 2022 and lost after them since. No rule
  chosen on 2016-21 would have seen it (the choice asked a negative difference; it was positive).
- Share of losing days: no condition moves it by more than 9 points for either strategy in either half.

## Against the expectation
Expected (2) leaning (3): found (3). As expected, the market conditions (5, 6, 7) did not carry over, and for A the
coin's fall from its high did; as expected too, halving on it left Calmar unchanged. Not expected: B's response to
market sell-offs reversed sign between the halves.

## What this means for the lever (not a design)
- With these 9 notions, read at the daily close, **no component that halves A's or B's position would have cut their
  losses more than their gains on 2022-26.** Their losing days are the variance of a bet that pays on those same days,
  not a foreseeable negative expectation.
- The one separation that carries over (A, condition 1) marks days A is already leaving: the strategy's own exit does
  the job.
- B's reversal after market sell-offs (+49 bps difference before 2022, -34 after) is a change of behaviour between the
  halves, the kind `EXPIRY_17_RUN` measures; it is a finding about B, not a component.

## Untested (what this does not show)
- **Few falls:** the losing days cluster in few market episodes; the t is clustered by day, not by episode, so even the
  one carry-over (t -2.42) overstates the evidence.
- **The two strategies' days overlap** (both long, often the same coins and days): conditions were chosen per
  strategy; only A's was applied, so the overlap did not matter here.
- **One fixed scale (one half), at the daily close.** B is hourly: a component acting at each hour, on hourly measures,
  is not tested. Other scales and a continuous scaling (e.g. by the measure's size) are not tested.
- **Costs:** the change of scale is charged as a trade of half the position at the measured cost (included); the cap
  (3 × the account) and the safety stop are not in this arithmetic.
- **Notions not on the list:** funding, open interest, liquidations, volume, order books, the coins' correlation. The
  local data has funding for 2 coins only (AVAX, SOL; Binance, from 2023-11): not enough to read 2016-21.
- 9 conditions × 2 strategies on the first half: with 18 tries, one t ≤ -2 by chance is plausible (the choice rule
  does not correct for it).

## Next aspect to investigate (proposed, not done)
By the dead-end rule, taking the objective's words: *the data drawn* is the aspect not yet measured. A rise that breaks
in crypto is often crowded longs being closed (funding high, open interest high, then liquidations); none of the 9
notions sees crowding. **Recommended next:** a data step first: which history of funding and open interest exists for
the live file's coins (Kraken futures, others) and from when; I do not know whether any reaches 2016-21. If it starts
later, the choose/judge split must move (e.g. choose on 2019-22, judge on 2023-26), said before reading. Second, not
data: B's sign flip after market sell-offs (section 4) is worth one look in its own records (2018 and 2022 trades) before
any idea built on it.
