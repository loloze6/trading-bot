# Combination picture, crowding (2026-12-02): in a box, do more strategies active at once earn more, the same, or less per strategy? (written before the measure)

**The operator (2026-12-02):** "per regime box, is there a pattern between the number of strategies active at the
same time and the profitability in that box?" Asked of this session by the designer (session
`session_012maTgWM76oDznqZN8sKFQE`). No model call, no backtest: a picture, read from finished records. The workflow's
code and cards are not changed. Files: `topics/57_review/combination_picture/crowding/`.

## Purpose
One question: **when several strategies hold a position in the same box on the same coin and day, is each one's
profit the same as when it is alone (independent bets: more strategies help), higher (they confirm each other), or
lower (crowding: the same bet repeated)?**

Why: the combination's rule 4 keeps out a strategy too correlated with one already in on the days of their shared
boxes (0.6, provisional), and rule 5 runs each strategy at 1 ÷ the number in its most crowded box
(`orchestration/combine/card.md`). Both assume that strategies crowding one box are partly one bet. Nobody has measured
whether profit per strategy changes with how many are active together. v7 holds 19 of 122 candidates; its boxes hold
from 1 ("falling agitated short") to 13 ("falling calm long") strategies (`portfolios/v7/portfolio.json`, `box_counts`).

## The words (business first)
- **A coin-day:** one coin, one day, read at the day's close (hourly and 4-hour books too: the day's last bar).
- **A box:** the coin's regime that day (`common/regime.md`, read by the one reader `boxes.day_regimes`) and a side
  (long, short): twelve boxes. A coin-day whose regime is unknown is in no box and is left out.
- **Active:** a strategy is active on a coin-day when it holds a position at that day's close; its box is the coin's
  regime that day and its position's side.
- **Its return that coin-day:** what that position earns, from that close to the next close, in the same window
  (`boxes.read_book`'s convention: the position held at a close earns the next day's return).
- **n:** on a coin-day, the number of candidates active in one box. Buckets: 1, 2, 3, 4-5, 6-9, 10+.
- **The combination's return:** the equal-weight mean of the active strategies' returns that coin-day in that box.
- **Agreement:** on a coin-day, strategies active on the same side of the coin agree; strategies on opposite sides
  disagree.
- **Crowding as similarity:** for two strategies, the correlation of their returns on the coin-days both are active
  in the same box (at least 30 such coin-days, else unknown); on a coin-day, the mean of that correlation over the pairs
  of active strategies whose correlation is known.
- **A standard error by day:** coins move together on a day, so coin-days of one day are not independent bets. The
  coin-days of a cell are first averaged per day; the standard error is the spread of those daily means ÷ √(days).

## Method (every choice fixed before any number is read)
- **Strategies:** the 122 `candidates` of v7 (`orchestration/combine/portfolios/v7/portfolio.json`), each on its
  common record (`04_backtest/<run>/common/backtests/<id>/`: the 25 portfolio coins, the 32 windows of
  `research_2016.json`; never the final coins). Each marked **confirmed and paying** when its
  `orchestration/common_record/<run>/<id>.json` says step 5 "confirmed" and step 6 "profitable enough". Every table is
  also given restricted to v7's 19 strategies.
- **Reading a record:** `lib.coin_days`, `boxes.day_regimes` (the regime), the return as above; a coin-day held twice
  (overlapping windows) is kept once (the first window, as `combine.coin_day_regimes` does).
- **Measure 1, n and profit, box by box:** for each box and n bucket: coin-days, days, mean return per active
  strategy (over strategy-coin-days), mean of the combination (over coin-days), share of coin-days with a positive
  combination, the standard error by day of the combination. Also **the return per strategy above its own mean in
  the box** (each strategy's return minus that strategy's mean over all its coin-days in that box), so that a pattern
  is not only "different strategies are active at high n".
- **Measure 2, agreement:** each active strategy-coin-day classed by the coin-day's whole set of active candidates
  (every box of that coin and day): **alone** (the only one), **agreeing** (2 or more, all on its side),
  **disagreeing** (at least one on the other side). Return per strategy, by its side; agreeing also by how many agree.
- **Measure 3, similarity:** per box, coin-days with n ≥ 2 classed by their mean pair correlation (under 0.2, 0.2 to
  0.4, 0.4 to 0.6, 0.6 and over): return per strategy and above its own mean. The correlation is read on the same
  coin-days whose returns are compared (in-sample by construction; said in the reading).
- **Measure 4, control, the market:** per n bucket, the coin's own move over the day the positions earn (close to
  next close, from `trading-bot/local_data/kraken_<COIN>_1d.csv`): its mean size |r|, its mean r. Then measure 1's
  return per strategy above its own mean, by n, within thirds of the coin's move size (quiet, middle, strong; thirds
  of all coin-days in a box), so that a pattern is not "more strategies are active when the coin moves a lot".
- Why this cannot leak: it reads finished records after the fact for a picture; no rule, no strategy's decision uses
  it. The regime is the one reader's, from closes up to the day's close; the coin's move is read after the fact for
  the comparison only.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| C1 | **Flat:** profit per strategy about the same at every n (within 2 standard errors), box by box | measure 1, and the same above each strategy's own mean | the strategies are close to independent bets: more strategies in a box add profit at the same risk share; rule 5's 1 ÷ n cuts their size for nothing in money terms (it still caps risk) |
| C2 | **Falls with n:** less per strategy when many are active, more so when they are similar (measure 3) | measures 1 and 3 | crowding: they are the same bet; rule 4 is right to limit similar strategies, rule 5's 1 ÷ n is the right defence |
| C3 | **Rises with n:** more per strategy when several agree | measures 1 and 2 (agreeing above alone) | agreement confirms: a signal for sizing (more when several agree), which rule 5 does the opposite of; a topic card, not a change |
| C4 | **Explained by the market:** the pattern goes away within thirds of the coin's move | measure 4 | n is only a marker of strong days; neither rule 4 nor rule 5 is touched by it |
| C5 | **Mixed:** different by box, or too few coin-days at high n to say (standard errors larger than the differences) | measure 1's counts and errors | no rule change; say which boxes are readable |

## During the run
(filled while it runs)

## Reading
(filled after)
