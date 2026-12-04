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
(2026-12-04, about 01:30 Paris.) Every number is in a file of `runs/night_test_entry_day_box/` (scripts beside).
**Outcomes that happened: E2 (4 real flips, 1 by rounding), E3 (the portfolio changes, for the worse), E4 (the
target does not move), E5 = T2 (it does not carry across time), A1 (half and half), I1 (by the contract).**

### 0. The default changes nothing (`proof_default.md`)
v8 and v11 rebuilt (rules 1 to 5 from their own candidates, step 11, the analysis) with the code before the change
and with the changed code at its default: **16 of 16 files identical, byte for byte.** Against the stored files: v11
identical; v8 identical but for named differences (its `measures.json` lacks the `final_test` block step 12 added
later; the supply's counts of tried ideas, 1,548 then and 1,715 tonight; the twelve boxes' money and the box identical).

### 1. Rule 2 per box with (c) (`rule2.py`, `rule2.json`)
| | v8 (122 candidates) | v11 (129) |
|---|---|---|
| Pass rule 2 today | 89 | 92 |
| Pass with (c) | 84 | 87 |
| From pass to fail / from fail to pass | 5 / 0 | the same 5 / 0 |
Over the 472 boxes the candidates are placed in, the mean daily return in a box falls from 2.55 to 1.91 bps (entry
days add 13 % of days, each paying a cost); 4 placements change (a box crosses the 10 % line).
The five, each box that decides (mean daily return in the box, bps, today -> with (c)):
| Candidate | In v8 / v11? | Box that fails with (c) | Why |
|---|---|---|---|
| night9_fallcalmfade 074-01.b1.d2 (the steep-slide fade, short) | **yes (weight 0.2)** | falling agitated short +0.8 -> **-2.5** (its main box falling calm short +22.6 -> +6.8 stays) | the box earns less than its entry costs |
| retest_monday 011-01 ...b1 turbulent weekend-fall rebound | **yes (0.1)** | falling calm long +3.0 -> **-0.3** | the same |
| paying_rerun 020-03.b2 (resistance breakout) | no (rule 4) | falling agitated long +0.2 -> **-0.6** | the same |
| paying_rerun 018-02 (hourly breakout, 1h) | no (rule 4) | falling agitated long, -0.8 today at 9.97 % presence (not placed) -> -0.06 at 10.29 % (placed) | the entry days push a losing box over rule 1's 10 % |
| paying_rerun 006-04.g1 (squeeze break) | no (rule 4) | falling agitated long +0.6 -> **0.0** (+0.037 bps unrounded) | **rounding**: rule 2 reads `boxes.csv`'s return rounded to 5 decimals (`update.py:100`), true today as well |
Every deciding box sits within 3 bps of 0, on a day-mean of 476 to 2,515 days: the flips are boxes at the edge.

### 2. The portfolio rebuilt by rules 1 to 5 from the same candidates (`rebuild.py`, `compare.py`, `compare.json`)
| | v8 | v8 with (c) | v11 | v11 with (c) |
|---|---|---|---|---|
| Strategies | 15 | 13 (out: 074-01.b1.d2, 011-01 ...b1; in: none) | 16 | 14 (the same two out) |
| Sharpe | **2.161** | 2.108 | **2.154** | 2.100 |
| Yearly | +21.6 % | +22.9 % | +21.9 % | +23.3 % |
| Worst fall | **6.6 %** | 7.5 % | **6.7 %** | 7.5 % |
| Yearly at a 20 % worst fall (scale) | **+80.1 %** (x 3.15) | +72.8 % (x 2.77) | **+78.7 %** (x 3.07) | +73.5 % (x 2.75) |
| Weak windows | 6 (w12, 18, 21, 28, 30, 31) | 8 (adds w8, w9, w19; w31 out) | 7 | 8 |
The yearly return rises because the two leave crowded boxes (the 9 others' weights go from 0.10 to 0.11, the falling
calm wide book from 0.33 to 0.50); the risk rises more. By year (v8 -> with (c), chained window returns): 2016 +23.2 ->
+25.7 %; 2017 +59.3 -> +65.9; **2018 +10.3 -> +3.8**; 2019 +16.0 -> +15.9; 2020 +44.6 -> +49.5; 2021 +34.5 -> +38.7;
**2022 +3.5 -> +2.4**; 2023 +21.3 -> +25.1; 2024 +27.5 -> +27.8; 2025 +0.0 -> +1.4; 2026 +1.5 -> +3.0. What goes is
v8's one working short (074-01.b1.d2, falling calm short): the falling years (2018, 2022) lose, as the operator's
decision of 2026-12-02 warned when it kept it ("asking step 6 there too drops v7's working shorts").
**(c)+(a) gives the same portfolio** ((a) is reporting only; `versions/entry_day_split/`).

### 3. The direction (`compare.json`; `same_books/`)
On **the same books** (v8's 15, analysed with (c)+(a)): the need is unchanged (it is the market's), the supply of a
box moves by at most 1.8 points (falling calm long -1.8, falling calm short -1.4, choppy agitated long -1.0), the
"no position at the close" line goes from **-6.84 to -0.29** points (the intraday round trips left).
| Ranking (score / (1 + failed tries), tries read tonight) | v8 today | v8, same books with (c) | v8 rebuilt with (c) |
|---|---|---|---|
| 1 | **choppy agitated, long** 57.06 (0 failed) | **choppy agitated, long** 58.08 | **choppy agitated, long** 54.98 |
| 2 | falling agitated, long 22.23 (66.68 / 3) | 22.34 | 23.36 |
| 3 | rising agitated, long 6.17 (166.63 / 27) | 6.16 | 5.09 |
| By the money alone (direction.json) | rising agitated, long | the same | the same |
**The loop's next target does not change** (v11: the same picture). Found: in the rebuilt version the **need** moves
too (rising agitated long 200.5 -> 172.5) although the market did not: the analysis reads a coin-day's regime from the
first book that has it (`analyse_portfolio.py:346`), and the hourly books read another regime (item 8); when two daily
books leave, more coin-days take an hourly book's regime. A defect of the need's reading (it depends on which books
are in), not of (c); for a topic card.

### 4. The time-split guard (`time_split.py`, `time_split.json`; as `BOX_RULES_TIME_TEST_RUN.md`)
Rule 2's box check read on windows 1 to 18, each convention; judged on windows 19 to 32 (1,690 days).
| v8's candidates | Admitted | Strategies | Sharpe | Yearly | Worst fall | At a 20 % fall |
|---|---|---|---|---|---|---|
| Today's convention, read on 1-18 | 84 | 10 | **1.37** | +12.0 % | **6.5 %** | **+40.4 %** |
| With (c), read on 1-18 | 83 | 9 (out: 031-01.g1, weekly gain) | 1.34 | +13.1 % | 7.8 % | +36.6 % |
(Today's row reproduces `BOX_RULES_TIME_TEST_RUN.md`'s option A read on 2016-2021 to the decimal.) **(c) beats today's
in 5 of 14 windows at equal risk** (the chance of 5 or more by a coin toss: 91 %): **T2, it does not carry.** v11's
candidates: the same (Sharpe 1.34 against 1.37, +36.0 % against +39.7 % at a 20 % fall, 5 of 14).

### 5. (a): "no box" split in two (`same_books/split_only/`)
| v8, points | Today | Warm-up | Unsettled |
|---|---|---|---|
| No box | 67.3 | **32.9** | **34.4** |
Against the reading's causes (warm-up 32.5, unsettled 33.8, a gap in the record 0.9): the same within 0.4 points (the
gap's coin-days go to "unsettled"; the warm-up is read by days of the record's own price file). The sums are exact
(the contributions add up as before); the direction does not read it. v11: 32.9 / 34.4.

### 6. Item 8, a CHECK: the 1h/4h books' regime differs from the daily one **by the contract, not a defect**
(`item8_regime_bar_size.py`, `item8_v8.json`.) On v8's hourly and 4-hour books, each coin-day's regime as the box
reader reads it (`boxes.py:39`, `R.with_columns`) against the contract's own calculation at the record's bar size and
against the daily one:
| Bar | Coin-days | Same as the contract at its bar size | Same as the daily regime | Trend differs | Agitation differs |
|---|---|---|---|---|---|
| 1h | 99,964 | **100 %** | 77.5 % | 5.7 % | 17.7 % |
| 4h | 33,607 | **100 %** | 81.2 % | 3.7 % | 15.5 % |
Why: the contract computes a record's regime at its own bar size (`common/regime.md:69`, "Other bar sizes: the
lengths are in days and multiplied by the bars per day ... carried over, not chosen: the operator decides other bar
sizes later"). The code: `regime.py:217` `per_day(bar)` (24 for 1h, 6 for 4h); `regime.py:101` the 200-day mean and
the 20-day hold in bars (`days * per_day`); `regime.py:112` the 90-day swing on hourly returns; `regime.py:249`
`bar_states` computes on the record's bar closes; `regime.py:349` `with_columns` (these records predate the contract:
no columns, so the reader computes them at `record_bar(record)`). The agitation differs most: a swing of hourly
returns and a 20-day hold counted in hourly bars (480 in a row) are not the daily ones. **So it is as the contract
says**; what is open is the contract's choice for the portfolio: one coin-day can sit in two boxes across books, and
the analysis's need takes the first book's (above, 3). A question for the operator (should the boxes of the portfolio
read the daily regime for every book?), noted, not proposed here.

## Step back
- (c) is the right accounting (a box carries its entry and its exit) and it moves little money (6.5 points of 211.6).
  Its only effect on a decision is through rule 2, where it turns boxes within 3 bps of 0 to a loss: two strategies of
  v8 leave, one of them its working short, and the portfolio is worse on the whole period (80.1 % -> 72.8 % at a 20 %
  fall) and across time (5 of 14). Read plainly: **rule 2's "above 0 in every box" decides on boxes whose mean is
  noise** (the flips are 0.2 to 3 bps on hundreds of days; one is a rounding). Whichever convention, the edge decides.
- Not chosen on results: (c) is not rejected because it scores less; it is not adopted because the test gives no
  reason to (no gain anywhere, a loss that carries), and because the thing it would change, rule 2's knife edge, is
  better looked at as itself.

## Recommendation (one): adopt (a); not (c) for now
| | Adopt? | Why |
|---|---|---|
| **(a)** "no box" split into warm-up and unsettled | **yes** | reporting only; the sums stay exact; it shows at once that half of the third does not recur live; no rule reads it |
| **(c)** entry day in the box opened | **no, for now** | it changes no target, costs the portfolio 2 strategies (one its working short) and does not carry across time (5 of 14); in the analysis alone it would make two conventions for one notion ("a coin-day's box"). The question it raises is rule 2's edge: a topic, below |
For topic cards, the operator's to decide (nothing built): (1) **rule 2 at the edge**: boxes within a few bps of 0
decide admission, and the test reads a value rounded to 0.1 bps (`update.py:100`); (2) **the need's regime depends on
which books are in** (`analyse_portfolio.py:346` with item 8's hourly regimes); (3) item 8's question: daily regime for
every book's box in the portfolio. If (a) is adopted: the options' code is on this branch (`--split-no-box`,
`split_no_box=True`, default off); adopting means making it the default, writing the two groups in
`common/contribution.md` first, and rerunning the analyses (the operator's go; shared code under `steps_cards/`, not
`trading-bot/`).

**Cards' tests:** `VENV_PYTHON -m pytest -q strategy_designer_v2/steps_cards` on this branch: **345 passed** (7 min 39 s; 343 before, plus the two hand-made tests of the options: `test_boxes.py`, `test_analyse_portfolio.py`). Venv `/home/user/venv` created from `trading-bot/requirements.txt`. Nothing refused by a permission check; nothing in `trading-bot/`, `combine/portfolios/` or `portfolio_analysis/<v>/` written; no final coin, no holdout file read.
