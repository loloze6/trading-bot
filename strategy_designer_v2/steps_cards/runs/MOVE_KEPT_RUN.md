# MOVE_KEPT (2026-12-09): how much of each trade's move do v21's strategies keep, by kind of market? (written before the measure)

**The operator (2026-12-09):** v21's 17 strategies weakened from 2022 in falling markets (`runs/EXPIRY_17_RUN.md` on
branch `test-expiry-17`: 16 of 17 lower, also on the old coins only). A rebound in a falling market is several percent,
far above the fees (about 0.1 %). If ideas there do not pay, it is not that the move is too small: the strategy does not
keep the move. It closes on the clock (`min_holding_bars`, `common/forecast.md` point 7), not when the move is done.
Topic 35 holds the first evidence (a bounce peaked at bar +2 and was given back by +5). No model call, no backtest,
nothing in `trading-bot/` changed: existing records only.

## Purpose
Measure, per trade, the share of the move the strategy keeps, and the money it leaves on the table, by kind of market,
before 2022 and from 2022, long and short apart. Say which of the three outcomes below holds. If the exit is at fault,
say what a strategy's own component would need to see to lower its forecast when the move is done (how far into the
trade the peak comes, how much is given back after it). The component is not designed or built here.

## The words
| Word | Meaning |
|---|---|
| A strategy | one of the 17 books of v21 (`orchestration/combine/portfolios/v21/portfolio.json`, `books`) |
| A trade | one trade of the engine's trade diagnostics of the strategy's common record (`04_backtest/<run>/common/backtests/<id>/<coin>/windows/trade_diagnostics.json.gz`), every coin and window of the record; deduplicated on (coin, side, entry time) as combine deduplicates coin-days |
| Entry, exit | the engine's fill prices (`entry_price`, `exit_price`): entry at the close of the entry bar, exit at the close of the exit bar |
| Realised gain | the engine's `realized_return`, in %: the move from entry to exit price in the trade's direction, before fees |
| MFE (best gain reached) | the highest gain, in the trade's direction, reached at any bar's high (long) or low (short) **after the entry bar, up to the exit bar**, from the entry price, in %, at least 0. Recomputed here for every trade from the local price files, as `topics/47_review/clean_excursions.py` does (topic 48, point 10): records made before 2026-11-23 include the entry bar, whose high and low come before the entry. For records made after, the engine's value is the same measure: the script reports how many trades match, as a check |
| Share kept | realised / MFE, per trade. Undefined when MFE is 0 (the trade never gained after entry): those trades are counted apart, not in the median. Reported as the median per trade and as the sum of realised over the sum of MFE |
| Left on the table | MFE minus realised, in % per trade |
| The peak | the first bar after the entry bar whose high (long) or low (short) gives the MFE; its place = bars after entry, and that number over the trade's bars held (`holding_bars`) |
| Given back | MFE minus realised, as a share of MFE, for trades whose MFE is at least 1 % |
| Kind of market (i): the coin's regime at entry | the record's regime columns (`regime_trend`, `regime_agitation`, read through `boxes.day_regimes`, the one place a regime is read) at the last day's close at or before the entry bar: rising / choppy / falling x calm / agitated. Daily book: the entry day's close; an hourly or 4-hour book: the previous day's close unless the entry bar is the day's last bar. Unknown regime: counted apart |
| Kind of market (ii): the window's market | the trade's entry window (`04_backtest/windows/research_2016.json`, by its test dates) is up when v21's `orchestration/portfolio_analysis/v21/periods.csv` `holding_return` > 0, down when < 0 (the definition of EXPIRY_17) |
| Before / from 2022 | the trade's entry before 2022-01-01 / from it (windows 1-18 / 19-32) |
| Source of return | from the strategy's category (`common/idea_category.py`, read as the portfolio analysis reads it, `category_of`): trend, reversal, seasonality; a strategy with two sources counts in both; "none named" apart |

## What is measured (`runs/move_kept/move_kept.py`; two measures added after the first reading, below the outcomes)
One table of trades (kept out of git; rebuilt by the script). Then, by group: trades, median MFE, median realised,
median share kept, sum realised / sum MFE, median left on the table, trades with MFE 0; and for the peak: median bar of
the peak, median peak place over bars held, median given back. The groups: kind (i) by trend element (rising, choppy,
falling) and by the full regime; kind (ii) up / down window; each before 2022 and from 2022; long and short apart; by
source of return.

## The comparison, fixed before reading
**Primary: per strategy, not pooled.** The hourly books have far more trades than the daily ones; pooled figures would
be a few books' figures (topic 48, observation 6). So for each strategy and side, the median share kept and the median
MFE of its trades in **falling** and in **rising** regimes at entry (kind i), each with at least 20 trades with MFE > 0.
Then:
- **A**: the number of strategy-sides whose median share kept is lower in falling than in rising, out of those with
  enough trades in both; and the median, across them, of (share kept falling - share kept rising), in points.
- **B**: the median, across the same strategy-sides, of (median MFE falling / median MFE rising).
- The same on kind (ii) (down window against up window), and A and B from 2022 only.
- Pooled figures (all trades) are given beside, as reading, not as the test.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| (1) | **The exit is at fault in falling markets**: the move is there, the strategy gives it back | A: at least two thirds of strategy-sides lower in falling, and the median difference at least 10 points lower; and B at least 0.9 (MFE in falling as large as in rising, or larger) |
| (2) | **Not the exit** | A: about half lower (at most 60 % of strategy-sides) or the median difference under 5 points; **or** B under 0.75 (MFE itself small in falling markets) |
| (3) | **Mixed** | anything else, e.g. (1) holds only for one source of return, one side, one reading of the market, or only from 2022 |

Whatever the outcome, the share kept is also read on its own level: if strategies keep a small share of the move in
every kind of market (e.g. under 30 % everywhere), the exit leaves money everywhere, not only in falls; that is said.

## Limits, said before
- "Falling" at entry is the coin's regime, read at a day's close; a rebound idea enters at the bottom of a fall, so many
  of its trades are in "falling" by construction. That is the case the operator asks about.
- MFE is measured on highs and lows; no exit at the close could keep all of it. A share kept of 100 % is not reachable;
  the comparison between markets is what matters.
- An engine trade can hold several bets (forecast 7): its exit is the position back to flat, not one bet's horizon.
- The records' trades are each strategy's whole record on every coin, not only v21's boxes for it.
- Selected on all 32 windows (EXPIRY_17's limit): from 2022 is not out of sample.

## Added after the first reading (2026-12-09, before writing the reading)
Two measures, added because the first tables could not be read without them; the test above is unchanged.
| Added | Why |
|---|---|
| **The best close** reached after the entry bar, up to the exit bar, in the trade's direction, and its bar (the peak's place below uses it) | a strategy decides at a bar's close: the best close is what an exit decided at a close could have kept; the high is not reachable that way. Half the trades last one bar, where MFE (on the high) is given back inside the bar |
| **A random entry (the baseline)**: per trade, the same coin, side and bars held, entered at a random bar of the same test window (5 draws, their mean; from the bar's close, no fees, no slippage). Compared by means and sums only | a coin with no idea also reaches a large MFE and gives most of it back (a price path's best point lies well above where it ends). Without a baseline, "the strategy gives the move back" and "the coin goes up and down" read the same |

## Reading
(2026-12-09, about 14:50 Paris; `runs/move_kept/summary.json`, `groups.csv`, `per_strategy.csv`; the table of trades
`trades.csv.gz` is rebuilt by the script in about 1 minute, kept out of git)

**64,256 trades** of the 17 strategies (53,964 long, 10,292 short). 312 have no matching price bar (left out of the
excursions). 17,241 have no regime at entry (80 % of a coin's first year has none, the regime's history not being
ready; after it, the records themselves have no regime on about 19 % of coin-days): left out of reading (i), kept in
(ii). Check: 63,944 trades come from records made after 2026-11-23; on 98.4 % of them the MFE recomputed here equals
the engine's within 0.01 point (all the records are recent: the entry-bar fix was not needed, the recomputation agrees).

**Outcome: (3), mixed.** By the rules fixed before reading:

| Reading | Strategy-sides compared | Share kept lower in falling / down | Median difference, points | MFE falling / rising (median ratio) | By the rule |
|---|---|---|---|---|---|
| (i) coin's regime at entry, all years | 17 | 11 | -3.5 | 0.85 | (2): difference under 5 points |
| (i) before 2022 | 14 | 5 | +2.4 | 0.76 | (2) |
| (i) from 2022 | 17 | 12 | -6.6 | 0.92 | between (1) and (2) |
| (ii) window down vs up, all years | 21 | 16 | -10.4 | 0.94 | (1) |
| (ii) long only | 15 | **15** | -12.3 | 0.91 | (1) |
| (ii) long, before 2022 / from 2022 | 15 / 15 | 11 / 11 | -18.1 / -14.6 | 0.98 / 0.90 | (1) / (1) |
| (ii) short only | 6 | 1 | +21.6 | 1.59 | shorts keep more in down windows (on their side) |

So: long books keep clearly less of the move in down windows, with a move nearly as large, before 2022 as much as
from 2022; by the coin's own regime at entry the difference is small.

**The level is low everywhere.** Long trades: median MFE 2.1 %, median realised 0.10 %, median share kept 14 % (28 %
before 2022, 5 % from 2022; sum of realised over sum of MFE 23 % then 8 %). Left on the table: median 2.4 points a
trade. Short trades keep a negative share (median -25 %). The MFE itself did not shrink from 2022 for longs (median
2.14 % before, 2.13 % from).

### The baseline changes the reading
A random long entry of the same coin and length gives the same pattern in down windows: it keeps -3 % of its MFE before
2022 and -7 % from 2022 (sum of realised over sum of MFE), against +26 % and +21 % in up windows. A long position held
in a falling window gives its gains back whatever the idea: the outcome (1) on reading (ii) is mostly that.

What separates the strategies from a random entry, long, mean per trade in %:

| Long trades | Best close reached: strategy / random | Realised: strategy / random |
|---|---|---|
| down windows, before 2022 (6,857 trades) | 2.81 / 2.24 | +0.26 / -0.16 |
| down windows, from 2022 (15,978) | **1.62 / 1.72** | **-0.64 / -0.28** |
| up windows, before 2022 (13,238) | 4.29 / 3.58 | +2.04 / +1.54 |
| up windows, from 2022 (17,891) | 3.86 / 3.33 | +1.34 / +1.18 |

Per strategy-side (at least 30 trades in the group; both sides):

| Group | Strategy-sides | Best close above random | Median excess, points | Realised above random | Move above random by 0.2 point or more, yet realised not |
|---|---|---|---|---|---|
| down windows, before 2022 | 21 | 16 | +1.03 | 16 | 2 |
| down windows, from 2022 | 21 | **10** | **-0.04** | 8 | **1** |
| up windows, before 2022 | 19 | 12 | +0.33 | 15 | 0 |
| up windows, from 2022 | 21 | 14 | +0.34 | 12 | 1 |

**From 2022 in down windows, the strategies' entries find no larger move than a random entry** (half the strategies
above, half below, median -0.04 point at the best close); before 2022 they found one (16 of 21, +1.03 point). The case
the operator describes, a move above chance that the strategy then gives back, is found in 1 or 2 strategy-sides of 21.
On this measure, the weakening in falling markets from 2022 is at the entry (the move is no longer there beyond what
the coin does anyway), not at the exit. By source, long, down windows (all years): trend entries reach the same best
close as random (2.88 / 2.91) and end worse (-0.75 / -0.34); reversal entries are the same as random (2.08 / 2.06,
-0.18 / -0.20); seasonality entries above it (0.80 / 0.38, +0.24 / -0.23).

**One place where the operator's picture holds from 2022:** daily long trades held 3 bars or more in down windows
(1,764 trades): best close 5.96 % against 4.69 % random (a move 1.3 points above chance), realised -1.04 % against
-0.86 %: the extra move is reached, then given back entirely. Before 2022 the same trades kept part of it (best close
11.5 / 6.9, realised +1.6 / -0.8). Hourly long trades of 3+ bars from 2022 in down windows: best close below random
(3.60 / 4.49).

### What a component that lowers the forecast when the move is done would need to see
- **Only trades of 3 bars or more can be helped by a decision at a close.** 47 % of trades last one bar (56 % of daily
  trades), 62 % one or two. On a one-bar trade the move is given back inside the bar (mean MFE 3.2 % on the high, the
  close 0.4 %): no decision at a close can keep it. Trades of 1-2 bars sum to -834 points of realised gain, trades of
  3+ bars to +43,312: all the gain is in the longer trades.
- **Where the peak comes, trades of 3+ bars** (the best close): daily, bar 3 of a median 5-7 held (50-67 % of the way);
  hourly long, bar 6 to 22 of 13-77; 4-hour long, bar 4-5 of 8-10. The share of peaks in the first half of the trade is
  37 % to 58 % in every group, near the 50 % a price path with no pattern gives: **the peak does not come at a typical
  bar.** A shorter or longer horizon in time would not catch it.
- **How much is given back after it**, trades of 3+ bars with MFE of at least 1 %: median 77-111 % of the MFE on daily
  trades, 52-76 % on hourly long trades; daily long, down windows from 2022: mean best close 5.96 %, realised -1.04 %
  (7 points given back from the best close).
- So such a component would have to read something other than time: the price's giveback from the best close since
  entry, or a change in what made the entry, and it would only pay where the move is above chance (above: daily long
  trades of 3+ bars). Not designed here.

### What it shows, and what one change a practitioner would make
- The operator's statement, "the move is there, the strategy does not keep it", is true in raw numbers (a median MFE of
  2 %, far above fees, 86 % of it left) but it is also true of a random entry. Measured against a random entry, from
  2022 in falling windows the move itself is gone for most strategies; the exit is not the main fault.
- The one change: before any exit component, measure **each idea's move above a random entry** (best close and
  realised, by kind of market), as step 5 could. An exit can only keep a move the entry finds; from 2022 in falling
  markets that is the missing part. The exit component is worth testing on daily long ideas whose trades last 3+ bars.

### Untested, and limits
- Realised gains are before fees (the engine's `realized_return`). The baseline enters at the close with no slippage,
  the strategies at their fill price: differences under about 0.2 point are within that.
- Old coins only (EXPIRY_17 found the weakening on them too): not split here.
- The baseline keeps the coin, side, window and length, not the time of day or week (a seasonality idea's random entry
  is at any hour); not the regime either.
- Whole records on every coin, not only v21's boxes; selected on all 32 windows (from 2022 is not out of sample).
