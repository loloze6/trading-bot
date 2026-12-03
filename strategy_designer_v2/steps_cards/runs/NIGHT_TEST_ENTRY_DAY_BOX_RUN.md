# Night test (2026-12-03/04): an entry day in the box of the position it opens (c), and "no box" split in two (a) (written before the measure)

**Asked by the designer (2026-12-03, overnight, unattended), for the operator's 9:00 Paris reading:** "if you identify a
change, launch a session to test it with the amendment". A test on branch `night-test-entry-day-box` only: **nothing
is adopted** (the operator decides). Nothing in `trading-bot/`, no new version in `combine/portfolios/` (test versions
under `runs/night_test_entry_day_box/`), never the final coins, no backtest, no model call. The finding tested:
`NIGHT_READINGS_A25_B28_RUN.md`, readings 1 and 2.

## Purpose
The box convention reads a coin-day in the box of **the position held at the previous close** (`common/contribution.md`;
the box reader `combine/helper/boxes.py`, rule 2's "return in a box"). A daily book pays its entry cost on the day it
takes the position (the close shows the new position), and that day's previous close shows none: the cost falls
outside every box (v8: -7.96 points over 16,010 entries), while the exit cost sits inside the box. So rule 2 ("a
return above 0 in **each** box") judges every candidate on its boxes **without its entry costs**, and the direction's
supply counts the boxes' money without them. Question: **if an entry day is read in the box of the position it
opens, which candidates change at rule 2, does the portfolio change, and does the loop's next target change?** And,
for reading only: the 32 % of v8's money in "no box", split into warm-up and agitation unsettled.

## The amendments (one rule each, the same for every book; an option whose default is today's convention)
- **(c) An entry day belongs to the box of the position it opens.** A coin-day whose previous close shows no position
  and whose close shows one is read in the box of the position at that close: **its side, and the coin's regime at
  that close** (the close the decision was made at: the position that pays the cost is the one the decision opened,
  in the regime it was opened in). Every other coin-day keeps today's rule (the previous close's regime and side).
  It applies wherever a coin-day is put in a box by its position: the box reader (rule 1's presence, rule 2's return
  in a box) and the contributions (the analysis, the direction's supply). Rule 4's "days of a shared box" read the
  regime only (no side, no position): unchanged. The direction's need (a full position, no entry): unchanged.
  On the reading's example (074-01, AAVE, w17): the day 2021-05-30 (-0.034 %, the short's entry cost) moves from "no
  position at the close" to the short's box at the 05-30 close.
  Note: the reading's recommendation said "the regime stays the previous close's"; the designer's instruction says
  "its regime and side at the decision's close". This test follows the instruction (the decision's close); on daily
  books the two regimes differ only on a coin-day whose regime changes that very day.
- **(a) "No box" split into "warm-up" and "unsettled"** (the analysis only; reporting): a coin-day in no box is
  **warm-up** when the coin's price history at the close its box is read at, in the price file of the record's bar
  size, is shorter than the regime's full history (475 days: `regime.history_bars`, the agitation's 90 + 1 + 365 + 20
  - 1; it covers the trend's 220); **unsettled** otherwise (the coin has the history; an element has not held 20 days;
  this also holds the few coin-days with no previous day in the record, 96 on v8, counted apart in this report).
- **Default = today's convention** (both options off): every existing file unchanged. **Proof:** v8 and v11 rebuilt
  (rules 1 to 5 from their own candidates, step 11's measures, the analysis) with today's code before any change and
  with the changed code at its default: files identical, byte for byte; and against the stored v8 and v11, the
  differences named.

## Words
- **A candidate**: a v8 (122) or v11 (129) candidate (`portfolio.json`, `candidates`), read on its common record.
- **Rule 2 per box**: the candidate's mean next-day return on its coin-days in each box rule 1 places it in, above 0
  (`combine.choose`; step 5 confirmed on the common record as well).
- **The portfolio rebuilt**: rules 1 to 5 (rule 3 dropped) on the same candidates (`update.select`), measured by step
  11 (`update.measure`): Sharpe, yearly, worst fall, the yearly return at a 20 % worst fall; by year (window years).
- **The direction**: `analyse_portfolio`'s twelve boxes (need, supply, score = need - supply) and the ranking with the
  failed tries (`target_box.ranking`: score / (1 + failed tries), read tonight).
- **The time-split guard** (as `BOX_RULES_TIME_TEST_RUN.md`): rule 2's box check read on windows 1 to 18 only, the
  portfolio built from it, judged on windows 19 to 32; the convention with (c) against today's; each window's return
  at equal risk (the 20 %-fall scale of windows 19-32); the windows where (c) beats today's, and the luck figure (the
  chance of at least that many of 14 by a coin toss).

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| E1 | (c) changes no candidate's pass/fail at rule 2 (the entry cost is small against a box's mean: about 0.13 % of a position, once per trade) | rule 2's list, before/after | the convention is right as a reading but costs nothing in the portfolio: adopt for the reading's sake (the boxes carry their full cost), or not at all |
| E2 | (c) turns a few candidates from pass to fail (a box earning less than its entry costs), none from fail to pass | the same list | the convention matters: today's rule 2 admits boxes that pay less than they cost |
| E3 | (c) changes the portfolio (strategies out, others in), with a lower or higher Sharpe | the portfolio rebuilt | a choice for the operator, guarded by the time split |
| E4 | The direction's target stays rising agitated, long (v8: score +166.6, the second +66.7: the gap is far larger than the 8 points moved) | the twelve boxes before/after | the loop's next target does not move; the supply of every box falls by its entry costs |
| E5 | The time split: if the portfolio changes, (c)'s version beats today's on most windows 19-32 (T1) or not (T2) | the guard | whether a change is carried across time or chosen on the answers |
| A1 | "No box" is about half warm-up, half unsettled (the reading's 25 % + 23 % against 50 %, cause by cause) | (a)'s two groups | the split is the reading's, now in the analysis's table |
| I1 | Item 8: the 1h/4h books' regime is computed on their own bars by the contract (the lengths multiplied by the bars per day): their difference from the daily regime is by the contract, not a defect | the lines of code; the hourly records' columns against `regime.bar_states(coin, '1h')` | a question for the operator (whether the portfolio's boxes should read the daily regime for every book), not a fix |
| I2 | The hourly columns differ from the contract's own calculation | the same comparison | a defect: named with its lines |

## Method
`runs/night_test_entry_day_box/` (scripts and outputs). The changed code: `combine/helper/boxes.py` (`read_book`,
option `entry_day`), `combine/helper/update.py` (`cells`, `select`: passed through), `portfolio_analysis/helper/
analyse_portfolio.py` (`contributions`, `weighted`, `analyse`: options `entry_day` and `split_no_box`; the CLI flags
`--entry-day`, `--split-no-box`); defaults off.

## Results
(to be written after the measure)
