# EXPIRY_17 (2026-12-09): do v21's strategies weaken from 2022 in the same kind of market? (written before the measure)

**The operator (2026-12-09):** the assumption "ideas expire" must be confirmed before acting on it. No model call, no
backtest, nothing in `trading-bot/` changed: existing records only.

## Purpose
At the portfolio level (v21, `orchestration/portfolio_analysis/v21/periods.csv`), split by 4-month window and by whether
holding the coins rose or fell in the window:

| Market in the window | 2016-21 | 2022-26 |
|---|---|---|
| up (holding return > 0) | +12.8 % a window, Sharpe 3.2, 12 windows | +8.5 %, 2.2, 6 windows |
| down (holding return < 0) | +2.8 %, 0.9, 6 windows | -0.3 %, -0.1, 8 windows |

About 40 % of the drop comes from the mix (more down windows from 2022), about 60 % from weaker results in the same
kind of market. One question: **is that 60 % a weakening shared by most strategies (expiry), or chance?**

## The words
| Word | Meaning |
|---|---|
| A strategy | one of the 17 books of v21 (`orchestration/combine/portfolios/v21/portfolio.json`, field `books`) |
| Its daily return | its common record on the portfolio coins, read as the portfolio analysis reads it (`analyse_portfolio.book_coin_days`), then as "a portfolio of that strategy alone" (`analyse_portfolio.weighted`, weight 1): a day's return = the mean of its coins' returns that day (the coins with a return that day). Its whole record, not only v21's boxes for it |
| A window | a 4-month test window of `04_backtest/windows/research_2016.json`, by number (1 = 2016-01 ... 32 = 2026-05) |
| Before / from 2022 | windows 1 to 18 (first day before 2022-01-01) / windows 19 to 32 |
| The kind of window | up when v21's `periods.csv` `holding_return` > 0, down when < 0: one definition for every strategy (12 up and 6 down before, 6 up and 8 down from 2022) |
| A strategy's result in a group of windows | its **Sharpe** on its daily returns pooled over those windows (step 6's `sharpe`: mean / std x sqrt(365)), and its **mean return per window** (each window's daily returns chained, then averaged over the group's windows) |
| Lower from 2022 | its Sharpe from 2022 below its Sharpe before, in the same kind of window |
| Days in a position | days on which it held a position on at least one coin at the previous close, over the 32 windows |
| Idea kind | from its category's source of return (`common/idea_category.py`, read as the portfolio analysis reads it, `category_of`): trend (continuation), reversal, seasonality (calendar); a strategy with several sources is counted in each |

## What is measured (`runs/expiry_17/expiry_17.py`)
For each of the 17: Sharpe and mean return per window, before and from 2022, in up windows and in down windows; days in
a position; its source of return and information.
Then, separately for up windows and for down windows: the number of strategies lower from 2022, and a **sign test**
across the 17 (two-sided binomial, p = 1/2; a tie, equal Sharpe, is left out). The same counts per idea kind (counts
only, no further test).

## Expected outcomes, fixed before reading
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| E1 | **A real weakening** | in a kind of market, most strategies lower from 2022, sign test p < 0.05, in both up and down windows | "ideas expire" is supported at the strategy level: worth acting on (e.g. a measure of a strategy's recent result in the selection) |
| E2 | **Chance** | changes go both ways, neither sign test significant (p >= 0.05) | the portfolio's 60 % is not a shared weakening; no action on expiry; the few windows (2018 one episode) explain it as well |
| E3 | **Mixed** | one kind significant, the other not (e.g. weakening in down markets only) | expiry is supported only in that kind of market; the next question is why there (e.g. which idea kind carries it) |

## Limits, said before
- **"From 2022" is not out of sample.** The 17 were selected using all 32 windows, 2022-26 included: a strategy that
  weakened a lot from 2022 is less likely to be in v21. This biases the test toward E2 (against finding expiry).
- **Before 2022 only 9 coins have data**; from 2022 more coins enter. "Before" and "from 2022" differ in the coins, not
  only in the time. Not separated here.
- The kind of window is the portfolio's holding return, not each strategy's own coins.
- Pooled Sharpe over few windows (6 down windows before) is noisy; the sign test counts directions, not sizes.

## Reading
(2026-12-09, about 15:00 Paris; `runs/expiry_17/per_strategy.csv`, `summary.json`; the script ran in 50 s)

**Outcome: E3, mixed.** The strategies weaken from 2022 in down markets, and not significantly in up markets.

| Kind of window | Lower from 2022 | Higher | Sign test, two-sided p | Median change of Sharpe | Lower by more than 0.3 / higher by more than 0.3 |
|---|---|---|---|---|---|
| up (12 before, 6 from 2022) | 11 | 6 | **0.33**, not significant | -0.27 | 8 / 4 |
| down (6 before, 8 from 2022) | 16 | 1 | **0.0003**, significant | -0.45 | 11 / 1 |

Same 17 strategies, same windows, same definition of the kind of window for all. One of the 16 is near a tie: 092-01
in down windows, 0.133 then 0.132.

### Per strategy
Sharpe on daily returns pooled over the group's windows; mean return per window in down windows, in %; days in a
position over 3,864 days. Key: idea number and its last name.

| Strategy | Source of return | Information | Sharpe up: before → from 2022 | Sharpe down: before → from 2022 | Mean per down window, % | Days in a position |
|---|---|---|---|---|---|---|
| 077-01 choppy-agitated-width-graded-rebound | none named | price | 0.91 → 1.22 | 1.57 → -0.14 | +1.8 → -0.1 | 333 |
| 074-01 run-break-fade-steep-slide | trend | price | 0.05 → -2.00 | 1.56 → 0.28 | +5.8 → +0.7 | 817 |
| 026-04 heavy-weekend-falls-continue | trend + seasonality | price + volume + calendar | 0.35 → -0.10 | 0.29 → 0.75 | +0.2 → +1.8 | 190 |
| 031-01 volatile-down-day-next-day-rebound | reversal | price | 0.94 → 0.57 | 0.78 → 0.55 | +2.6 → +1.5 | 1197 |
| 030-03 heavy-volume-bottom-close-rebound | reversal | price + volume | 0.99 → 0.92 | 1.04 → 0.52 | +2.5 → +1.3 | 1362 |
| 103-02 wide-day-lift-more-coins | none named | price | 0.50 → 2.13 | -0.20 → -0.65 | -0.6 → -1.4 | 1114 |
| 092-01 long-run-pause-continues | trend | price | 2.08 → 1.89 | 0.13 → 0.13 | +0.4 → +0.3 | 2937 |
| 028-04 quiet-dip-in-uptrend-recovers | reversal | price + volume | 1.91 → 0.20 | -0.45 → -1.71 | -2.5 → -7.4 | 2346 |
| 031-01 thursday-rise-into-weekend | trend + seasonality | price + calendar | 1.54 → 1.82 | 0.94 → 0.11 | +3.1 → +0.4 | 932 |
| 031-01 weekly-gains-carry-into-saturday | trend + seasonality | price + calendar | 1.02 → 1.16 | -0.04 → -0.08 | -0.1 → -0.1 | 468 |
| 032-01 calm-chop-continuation-lean | trend | price | 1.87 → 0.10 | 0.72 → 0.46 | +5.7 → +3.0 | 3772 |
| 001-01 high-rsi-trend-continuation | trend | price | 2.82 → 2.36 | -0.39 → -1.37 | -2.4 → -5.1 | 3316 |
| 018-05 plunge-in-uptrend-rebounds | trend + reversal | price | 2.53 → 2.26 | -0.46 → -1.07 | -3.6 → -7.7 | 3231 |
| 067-02 calm-choppy-month-rise-continues | trend | price | 0.55 → 1.31 | 0.21 → 0.17 | +0.6 → +0.3 | 1727 |
| 011-01 weekend-reversal-in-rising-volatility | reversal + seasonality | price + calendar | -0.00 → 1.05 | 1.17 → 0.20 | +4.1 → +0.6 | 903 |
| 011-01 turbulent-weekend-fall-rebound | reversal + seasonality | price + calendar | 1.44 → 0.82 | 0.65 → 0.33 | +2.4 → +0.8 | 581 |
| 026-03 saturday-continuation-with-weekly-trend | trend + seasonality | price + calendar | 1.59 → 0.34 | 0.66 → 0.21 | +1.7 → +0.5 | 810 |

### By kind of idea (counts only; a strategy with two sources counts in both; 2 strategies name no source)
| Kind | Strategies | Lower from 2022, up windows | Lower from 2022, down windows |
|---|---|---|---|
| trend | 10 | 7 | 9 |
| reversal | 6 | 5 | 6 |
| seasonality (calendar) | 6 | 3 | 5 |

The weakening in down windows is not in one kind of idea: all three kinds are lower in nearly every case.

### What it shows
- In down markets the drop is shared: 16 of 17 lower, most by a lot (11 by more than 0.3 of Sharpe). Not one or two
  strategies pulling the portfolio down. In up markets the changes go both ways (6 of 17 higher, 4 by more than 0.3).
- Three strategies that lose money in down windows lose more from 2022 (028-04, 001-01, 018-05: -2.4 to -3.6 % a
  window before, -5.1 to -7.7 % from 2022). Their losses in falls have grown.

### Why this is not yet "ideas expire" (what is untested)
- **Not out of sample.** The 17 were selected using all 32 windows, 2022-26 included. That bias works against finding a
  weakening, so it does not explain the 16 of 17 away; but "from 2022" is not a fresh test either.
- **The coins differ, more than said.** The records do not have 9 coins before 2022, they grow window by window: 2 coins
  in 2016, 6 or 7 in the 2018 down windows, 17 by late 2021, 25 from 2025 (record of 032-01). The before-2022 down
  windows are mostly 2018 on the oldest 6-7 coins; from 2022 they are 17-25 coins, including newer, smaller ones. The
  weakening in down markets may be the newer coins, not the time. Untested: the same comparison on the coins present
  before 2022 only.
- **The down windows are few and different.** Before 2022: 2018 (three windows, one episode, a -38 to -54 % fall each),
  2019-3, 2021-2 and 2021-3. From 2022: 2022 (three windows) and five milder ones. The depth and kind of fall is not
  held equal; a strategy may do well in a crash and badly in a slow slide, which would read as "weakening".
- The windows of one strategy are not independent of another's (same days, same coins): the 17 sign-test trials are
  correlated, so p = 0.0003 overstates the evidence. A common cause (the market's down windows from 2022 being of
  another kind) would move all 17 together.
- The kind of window is the portfolio's holding return on all coins, not each strategy's own.

### The next step a practitioner would take
One change: **rerun this measure on the coins present before 2022 only** (the same coins on both sides), down windows
first. If 16 of 17 still weaken there, the time explains it (expiry or a change of down-market kind); if not, the new
coins do. Proposed, not built: the operator decides.

---

# EXPIRY_17, second measure: the old coins only (written before the measure)

**The operator (2026-12-09, through the designer):** "Yes go" to the proposed next step.

## Purpose
The first measure compared before 2022 (few coins) with from 2022 (up to 25 coins). One question: **do the coins that
already traded before 2022 also weaken from 2022 in down windows?** If yes, the coins do not explain it; if not, the
newer coins do.

## The words (added to those above)
| Word | Meaning |
|---|---|
| A strategy's old coins | the coins of its common record with at least one usable window before 2022: at least one day with a return (`book_coin_days`, after its own warm-up) in windows 1 to 18. Per strategy, by one rule, because the records' warm-ups differ (the first measure counted 9 to 17 such coins) |
| Its newer coins | the other coins of its record: their first return is in window 19 or later, so they exist only from 2022 |
| Its result on a set of coins | as above (Sharpe on the pooled daily returns; mean return per window), with a day's return the mean over the set's coins that have a return that day |
| Coin-days | the number of (coin, day) returns a result rests on |

## What is measured (`runs/expiry_17/expiry_17.py --old-coins`, writing `old_coins_per_strategy.csv`, `old_coins_summary.json`)
For each of the 17, on its old coins only: Sharpe and mean per window, before and from 2022, in down windows then in up
windows; the coin-days of each group. Sign test across the 17 (two-sided, ties left out), median change.
Then, from 2022 only, in down and in up windows: its Sharpe on its newer coins beside its Sharpe on its old coins, with
the coin-days; the count of strategies whose newer coins do worse than its old coins (counts only). The union of the old
coins is listed.

## Expected outcomes, fixed before reading
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| A | **Not the coins** | on the old coins, down windows: sign test significant (p < 0.05), most lower from 2022 | the weakening is time, or the one-crash sample of 2018 (the next aspect to test: the kind of fall) |
| B | **The newer coins** | on the old coins, down windows: not significant, or signs mixed | the weakening came from the newer coins; the newer coins' from-2022 Sharpe should sit below the old coins' in the same windows |

## Limits, said before
- The old coins of a strategy are still few in 2016-2018 (2 to 7) and more in 2021: "before" is weighted toward 2021's
  coin-days, "from 2022" is on the same coins throughout.
- The same selection bias as above (chosen on all windows), the same correlation between the 17.

## Reading of the second measure
(2026-12-09, about 14:30 Paris; `runs/expiry_17/old_coins_per_strategy.csv`, `old_coins_summary.json`. The first
measure's files were rerun with the extended script and came out identical.)

**Outcome: A, not the coins.** On each strategy's old coins only, 14 of 17 are still lower from 2022 in down windows,
p = 0.013. The newer coins also do worse than the old ones in the same down windows (13 of 17), so they add to the drop,
but they do not make it.

The old coins: 17 coins have a return before 2022 in at least one record (AAVE, ADA, ALGO, ATOM, BCH, BTC, CRV, DOGE,
DOT, ETH, FIL, GRT, LTC, TRX, XMR, XRP, ZEC); per strategy 9 to 17, depending on its warm-up. Most enter only in
2020-21, so "before" on the old coins is mostly 2021's coin-days, with 2018 on the oldest 6-7.

### Down windows first
| | Lower from 2022 | Higher | Sign test p | Median change of Sharpe | Lower / higher by more than 0.3 | Coin-days before / from 2022 (summed over the 17) |
|---|---|---|---|---|---|---|
| Old coins only | 14 | 3 | **0.013** | -0.29 | 8 / 1 | 112,495 / 237,735 |
| All coins (first measure) | 16 | 1 | 0.0003 | -0.45 | 11 / 1 | |

From 2022, same down windows: newer coins below old coins for **13 of 17**; median Sharpe 0.18 on the old coins,
-0.23 on the newer (coin-days 237,735 old, 97,239 newer).

| Strategy | Old / newer coins | Old coins, Sharpe: before → from 2022 | Old coins, mean per window %: before → from 2022 | Old coins' coin-days before / from 2022 | Newer coins' Sharpe from 2022 | Newer coins' coin-days |
|---|---|---|---|---|---|---|
| 077-01 choppy-agitated-width-graded-rebound | 12 / 13 | 1.57 → 0.18 | +1.8 → +0.2 | 5,089 / 11,458 | -0.45 | 7,594 |
| 074-01 run-break-fade-steep-slide | 17 / 8 | 1.56 → 0.20 | +5.8 → +0.5 | 7,749 / 16,283 | 0.50 | 4,818 |
| 026-04 heavy-weekend-falls-continue | 17 / 8 | 0.29 → 0.74 | +0.2 → +1.8 | 7,749 / 16,283 | 0.90 | 4,818 |
| 031-01 volatile-down-day-next-day-rebound | 12 / 13 | 0.78 → 0.75 | +2.6 → +2.3 | 5,693 / 11,458 | 0.18 | 8,074 |
| 030-03 heavy-volume-bottom-close-rebound | 17 / 8 | 1.04 → 0.58 | +2.5 → +1.5 | 7,749 / 16,283 | -0.33 | 4,818 |
| 103-02 wide-day-lift-more-coins | 12 / 13 | -0.20 → -0.36 | -0.6 → -0.9 | 5,089 / 11,458 | -1.21 | 7,594 |
| 092-01 long-run-pause-continues | 17 / 8 | 0.13 → 0.04 | +0.4 → -0.0 | 7,749 / 16,283 | 0.13 | 4,818 |
| 028-04 quiet-dip-in-uptrend-recovers | 10 / 6 | -0.45 → -1.45 | -2.5 → -6.7 | 5,444 / 9,052 | -1.50 | 2,899 |
| 031-01 thursday-rise-into-weekend | 17 / 8 | 0.94 → 0.18 | +3.1 → +0.6 | 7,749 / 16,283 | 0.36 | 4,818 |
| 031-01 weekly-gains-carry-into-saturday | 17 / 8 | -0.04 → 0.07 | -0.1 → +0.1 | 7,749 / 16,283 | -0.99 | 4,818 |
| 032-01 calm-chop-continuation-lean | 17 / 8 | 0.72 → 0.42 | +5.7 → +2.7 | 7,265 / 16,283 | 0.29 | 4,456 |
| 001-01 high-rsi-trend-continuation | 17 / 8 | -0.39 → -1.24 | -2.4 → -4.8 | 7,749 / 16,283 | -1.57 | 4,818 |
| 018-05 plunge-in-uptrend-rebounds | 17 / 8 | -0.46 → -1.01 | -3.6 → -7.3 | 7,749 / 16,283 | -1.09 | 4,818 |
| 067-02 calm-choppy-month-rise-continues | 12 / 13 | 0.21 → 0.48 | +0.6 → +1.2 | 5,089 / 11,458 | -0.46 | 7,594 |
| 011-01 weekend-reversal-in-rising-volatility | 17 / 8 | 1.17 → 0.15 | +4.1 → +0.4 | 7,749 / 16,283 | 0.04 | 4,818 |
| 011-01 turbulent-weekend-fall-rebound | 9 / 14 | 0.65 → 0.36 | +2.4 → +0.9 | 3,875 / 8,563 | 0.22 | 7,713 |
| 026-03 saturday-continuation-with-weekly-trend | 12 / 13 | 0.66 → 0.38 | +1.7 → +1.0 | 5,210 / 11,458 | -0.23 | 7,953 |

### Then up windows
| | Lower from 2022 | Higher | Sign test p | Median change of Sharpe | Lower / higher by more than 0.3 | Coin-days before / from 2022 |
|---|---|---|---|---|---|---|
| Old coins only | 11 | 6 | 0.33 | -0.39 | 11 / 3 | 152,164 / 180,025 |
| All coins (first measure) | 11 | 6 | 0.33 | -0.27 | 8 / 4 | |

From 2022, same up windows: newer coins below old coins for 6 of 17; median Sharpe 0.84 old, 1.19 newer (coin-days
180,025 old, 91,997 newer). In rising markets the newer coins do better, not worse.

| Strategy | Old coins, Sharpe: before → from 2022 | Old coins, mean per window % | Coin-days before / from 2022 | Newer coins' Sharpe from 2022 | Newer coins' coin-days |
|---|---|---|---|---|---|
| 077-01 | 0.91 → 1.19 | +0.9 → +1.0 | 7,474 / 8,699 | 0.79 | 6,900 |
| 074-01 | 0.05 → -1.89 | +0.0 → -1.8 | 10,249 / 12,324 | -1.43 | 4,721 |
| 026-04 | 0.35 → -0.02 | +0.3 → -0.0 | 10,129 / 12,325 | -0.47 | 4,721 |
| 031-01 volatile-down-day | 0.94 → 0.58 | +3.9 → +1.7 | 7,715 / 8,699 | 0.49 | 7,264 |
| 030-03 | 0.99 → 0.60 | +3.0 → +1.0 | 10,249 / 12,324 | 1.49 | 4,721 |
| 103-02 | 0.50 → 2.03 | +0.9 → +6.5 | 7,474 / 8,699 | 1.71 | 6,900 |
| 092-01 | 2.08 → 1.64 | +12.6 → +7.4 | 10,249 / 12,325 | 2.06 | 4,721 |
| 028-04 | 1.91 → -0.13 | +12.6 → -0.9 | 8,324 / 6,762 | 1.19 | 2,658 |
| 031-01 thursday | 1.54 → 1.77 | +8.9 → +12.1 | 10,249 / 12,324 | 1.79 | 4,721 |
| 031-01 weekly-gains | 1.02 → 1.22 | +4.4 → +4.2 | 10,249 / 12,324 | 0.79 | 4,721 |
| 032-01 | 1.87 → -0.18 | +20.7 → -1.8 | 9,164 / 12,324 | 0.72 | 4,358 |
| 001-01 | 2.82 → 2.16 | +44.8 → +26.2 | 10,249 / 12,324 | 2.65 | 4,721 |
| 018-05 | 2.53 → 1.99 | +28.4 → +22.7 | 10,129 / 12,325 | 2.72 | 4,721 |
| 067-02 | 0.55 → 1.09 | +1.7 → +4.9 | 7,474 / 8,699 | 1.21 | 6,900 |
| 011-01 weekend-reversal | -0.00 → 0.84 | +0.2 → +3.1 | 10,249 / 12,324 | 1.31 | 4,721 |
| 011-01 turbulent-weekend | 1.44 → 0.69 | +6.5 → +1.5 | 5,786 / 6,524 | 0.85 | 7,386 |
| 026-03 | 1.59 → 0.39 | +5.4 → +1.1 | 6,752 / 8,700 | 0.29 | 7,142 |

### What it shows
- **In down windows the weakening holds on the same coins** (14 of 17, p = 0.013), smaller than on all coins (median
  -0.29 against -0.45). Roughly: the time explains most of it, the newer coins the rest (they do worse than the old ones
  in the same down windows, 13 of 17).
- **In up windows, nothing new:** 11 of 17 lower, not significant, on old coins as on all coins; the newer coins do
  better there.
- A correction to the brief: the records hold 9 to 17 coins with data before 2022 per strategy (17 in all), not 9;
  most of them start in 2020-21.

### Still untested
- **Time or the one crash.** "Before" in down windows is 2018 (three windows on 6-7 coins), 2019-3 and 2021-2/3; "from
  2022" is 2022 and five milder falls. A strategy that did well in 2018's crash and the 2021 summer fall and badly in
  slow slides reads the same as one whose idea faded. Not separated here. The next aspect: hold the kind of fall equal
  (e.g. compare down windows of similar depth, or before vs from 2022 leaving 2018 out).
- The same selection bias (chosen on all windows, which works against finding a weakening) and the correlation
  between the 17 (p overstates the evidence).
