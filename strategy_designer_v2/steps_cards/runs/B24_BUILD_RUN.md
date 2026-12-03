# B24 (2026-11-30): the portfolio's analysis by period, box and category, built and read on v6

**The operator (2026-11-30, through the designer):** option A of topic 59 and its eight decisions; "BUILD it ... each
change with its proof"; then "run the analysis on the current portfolio version and write its reading". No model
call, no backtest, no research run. Branch `portfolio-analysis-card`.

## Purpose
One question: **where, when and from what kind of idea does portfolio v6 pay, where does it not, and which one target
should the next run search?**

Why: the weak years were named by hand (2022, 2025, 2026: topic 57); the target box read the market only; the
category lived in a census. Topic 59 puts the three in one reading, by rules fixed before it.

## Method
- **What was built** (each with its proof below): the four definitions in force (`common/period.md`,
  `contribution.md`, `idea_category_record.md`, `direction.md`); the category recorded (`common/idea_category.py`,
  `idea_category_components.csv` moved from `topics/57_review/b21/`; step 3 writes `<id>_category.json`; `run_idea`
  and the common record copy it; the components step gives every new class its classing row); step 6's Calmar made one
  function (`calmar_parts`), read by step 6 and by the analysis; `orchestration/portfolio_analysis/` (card, helper,
  tests; called by `combine/helper/update.py` after each new version; `night_merge` commits its files); the direction
  in `common/target_box.py` (one flag, one file, one theme note, each part optional; `in_kinds` in `run_idea`'s row);
  `combine/helper/addition.py` by window.
- **The analysis of v6**: its 11 strategies at their built weights on their common records (25 coins, 32 windows,
  3,864 days, 55,782 coin-days); the regime in force (`regime.py`) at the previous close; step 6's bars read from
  `06_profitability/helper/rule.yaml` (Sharpe 0, Calmar 0.75); the supply from the 1,474 tested ideas (the census's
  reading) and the regime map's 133 paying books. Files: `orchestration/portfolio_analysis/v6/`.
- Why this cannot leak: finished records read after the fact; a coin-day's box uses the regime known at the previous
  close; no strategy's decision reads any of it.

## Expected outcomes
**Written after the build's first run of the analysis** (its weak windows and its box totals had been printed while
the code was being checked), so these are not pre-registered; they are kept to read the crossings against.
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | The weak windows are where the market falls, whatever the box | holding's mean daily return negative in every regime in the weak windows, positive in the others | the weak windows are a state of the whole market (as `runs/WEAK_YEARS_RUN.md` found by year) |
| P2 | The weak windows' loss is the long strategies stopping, not shorts losing | contributions in the weak windows: longs negative, shorts at or above 0 | what is missing is something that earns when longs stop |
| P3 | The category says something the box does not | in the weak windows, one source of return or horizon differs clearly from the others | the kind of idea is a direction of its own |

## The proofs (with counts)
| # | Proof | Result | File |
|---|---|---|---|
| a | The cards' tests | **before: 270 passed; after: 281 passed, 0 failed** (11 new: the category 4, the analysis 3, the direction 3, the classing 1; one test of run_brief updated: step 1 is told a run given kinds only) | |
| b | Contributions add up to the portfolio's result on v6 | sum of contributions = sum of the 3,864 daily returns, **difference 0.0**; the daily returns rebuilt give Sharpe 1.914 and yearly +21.0 %, as `measures.json`; the compounding gap (chained +649.8 % minus sum +207.0 %) is **+442.8 points** over ten years, shown per window (-0.2 to +1.4 points; the largest w5) | `orchestration/portfolio_analysis/v6/analysis.md`, `periods.csv` |
| c | The recorded category equals the census | **1,474 of 1,474 ideas, 7 fields each, 0 differences** | `b24_build/proof_category.py` |
| d | The weak windows the rule finds on v6 | **w18 (2021), w28 (2025), w30 (2025), w32 (2026)**: windows of 2025 and 2026, **none of 2022** (w19: Sharpe 0.48, Calmar 1.09; w20: 1.18, 2.41; w21: 0.59, 1.23: all pass). The rule was not moved | `v6/analysis.md`, section 1 |
| e | The direction with every window counted gives today's target box | **falling calm, long = falling calm, long** (`target_box.py auto`). The shares differ: v6's `boxes.csv` still holds the old 60-day profile's shares (B23 renamed its words only; falling calm 23.4 % there, 30.5 % by the regime in force); the rule on either gives the same box | `b24_build/proof_direction.txt` |
| f | `addition.py` on fixed inputs: the same numbers, regrouped by window | old and new code on the same inputs: **the whole-period row the same, the strategies entered, left and moved the same; per year, the windows' days add up to the year's days (11 of 11)**. The stored `additions/night11.md` is not reproduced by either code today: it was written before B23 (the portfolio rebuilt today places its books with the regime in force) | `b24_build/proof_addition.txt`, `addition_night11_by_window.md`, `addition_night11_by_year_before.md` |
| g | A run given no direction gets the same prompts | the theme note (the only part of the prompts that reads the direction) from the code before and after: **5 of 5 the same, byte for byte** (no direction, and the 4 boxed runs' files as written) | `b24_build/proof_prompts.py` |
| | The same version gives the same files | the analysis of v6 run twice: **5 of 5 files the same, byte for byte** | `orchestration/portfolio_analysis/v6/` |
| | Untested | step 3 writing the category file inside a real call (tested on the function, not through a model call); the components step's classing line from a real model answer (tested on hand-made answers); a run started with kinds of idea (no research run was asked) | |

## Reading
(2026-11-30, about 23:55 Paris; `orchestration/portfolio_analysis/v6/analysis.md`, its CSV files)

**Outcome: P1 and P2 hold; P3 does not.**

**1. The weak windows (by step 6's rule on each window).** 4 of 32: w30 (Sharpe -1.60, -3.7 %), w18 (-0.79, -1.7 %),
w32 (-0.43, -0.9 %), w28 (0.15, Calmar 0.29, +0.3 %); four stretches of one window. 2022's three windows pass (Sharpe
0.48 to 1.18), carried as `WEAK_YEARS_RUN.md` found by falling agitated; the weakest of them, w19, is fifth in the
ranking. The four weak windows cost **-5.7 points**; the 28 others earn **+212.7**.

**2. By box.** Over every window the long side earns almost all: longs +143 points, shorts +7 (falling calm short
+15.1, the others -5 to +0). In the weak windows: **longs -4.8, shorts +3.8** (the shorts earn in 4 weak windows about
what they earn in the 28 others, +3.6). The loss is the longs that stop (rising agitated long -3.5, choppy calm long
-1.8), not shorts that fail: **P2**.
**Holding by regime** (bps a day): in the weak windows every regime falls (-5.4 falling agitated to -29.8 rising
agitated); in the other windows every regime rises (+1.6 falling calm to +28.1 falling agitated). The regime does not
separate the weak days; the window does: **P1**, the weak-years diagnosis again, now by rule and by the regime in force.
**"No box": 73.2 of the 207 points** are earned on coin-days whose regime was unknown at the previous close (on 30 % of
the portfolio's coin-days a strategy held a position there); 75.9 of them outside the weak windows. A third of the result is outside
every box.

**3. By category.** v6's 11 strategies: sources trend (3), reversal (5), trend + seasonality (2), reversal +
seasonality (1); horizons days (10), weeks (1); every one compares a coin with its own past. Trend gives +128.8
points, reversal +48.8. In the weak windows every source and horizon is slightly negative (trend -2.9, reversal -2.8,
trend + seasonality -1.9; reversal + seasonality +2.0, one strategy): no kind of idea stands apart: **not P3**.

**4. The supply beside the need.** Of the 1,474 tested ideas, 994 name no regime in their plan and 333 more have no
known side: 147 are placed in a box. Falling calm long, the recommended box: 9 trend ideas tried, 1 reversal, 3 flow,
4 with no source named; **0 confirmed, 0 paying**: a cell tried and failed on trend, empty on carry, value,
volatility, seasonality, relative value and event. Falling agitated long holds 11 paying books (its 9 reversal, 2 with
no source named).

**5. The direction.** **Falling calm, long** (27.5 % of the weak windows' market days, no strategy naming it: score
0.275; next choppy calm long and short, 0.173). With every window counted, the same box. Inside it, **every source
of return and every horizon ties** (no paying strategy names the box): the rule names them all.

**Step back: what does it show, and what one change would a practitioner make?** The portfolio's weak windows are the
windows in which the whole market falls; its long strategies, which make nearly all its money, stop earning there,
and the box rule points to "falling calm, long", a box tried only with trend and reversal ideas, none confirmed. The
category adds no direction where nothing pays: in an empty box, need / (1 + supply) is the same for every kind of
idea, so `auto kinds` would tell the writer every kind. Three findings for the operator, none acted on:
1. **2022 is not weak by the rule** (it earned through falling agitated). The rule was not moved. If the operator
   still wants 2022 read as weak, the question is the definition of "pays" for a window, not this build.
2. **The kinds of idea tie** when the box has no paying strategy. What would make the second level discriminate is a
   decision: for example, count supply as tried ideas (a cell tried and failed weighs like a strategy already there),
   or read the kinds' need from where the portfolio's weak windows lose. Not built: one rule changes only on the
   operator's go.
3. **A third of the result is on coin-days of unknown regime** (the regime's warm-up and its 20-day holds). Whether
   the target box rule, which reads only known coin-days, misses where the money is: to measure, not assumed.

## Other places reading a fixed set of years (decision 8)
| Where | What | Rule or label | Done |
|---|---|---|---|
| `orchestration/combine/helper/addition.py` | the year table of what a run adds | a reading every run quotes | **changed** to windows under their year |
| `common/coins.py` `CHECK_FROM`, `common/lib.py` `halves` | the explore half (to 2021) and the check half (from 2022) of the data use | a rule of the data use (`data_use.md`), not a reading of the portfolio's years | left: it splits data by the operator's decision of 2026-11-26, in windows already |
| `common/lib.py` `EXPLORATION_FOLDS`, `CHECK_FOLDS` | folds A to D of the earlier data use | a rule of the earlier data use, by fold id | left (its runs' record) |
| `runs/WEAK_YEARS_RUN.md`, topic 57, `topics/57_review/weak_years/` | 2022, 2025, 2026 named by hand | readings | left (records); the analysis replaces the hand-named years from now on |
| `common/target_box.py` (`table_md`), `market_shares` docstrings | "2016-2026" | a label | left |
