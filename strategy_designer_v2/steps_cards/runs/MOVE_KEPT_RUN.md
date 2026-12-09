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

## What is measured (`runs/move_kept/move_kept.py`)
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

## Reading
(to be written after the run)
