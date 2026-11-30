# portfolio_analysis: what the portfolio's result is made of, and where the next run should search

**Status: proposed 2026-11-30, for the operator's review; not in force; not built.** Function card
(`../../HOW_WE_DESIGN_A_CARD.md`; no model call, so the AI section says why it has none). Topic 59. The operator,
2026-11-30: "a profitability check (normally done), but also a detailed analysis step of portfolio results including
time period analysis ... With these three (box / category / period) we could cross check and give a direction".

**Why here:** an orchestration function, like `combine` and `forward_record`, because it starts from a portfolio
version and makes no model call. Not inside `combine/`: `combine` answers "which portfolio" (steps 10 to 12); this
answers "what is it made of, and what does it lack", and its reader is the next run (`run_brief --target-box auto`),
not the portfolio. Its place in the chain: step 10b of `../../common/data_use.md`, section 4 (after a version is built,
before step 11 is read; it decides nothing for step 11).

## Business objective, one question
**Where, when and from what kind of idea does the portfolio earn, where does it not, and which one target should the
next run search to fill what it lacks?**
Why: the portfolio's weak years were found by hand, by calendar year, once (`../../runs/WEAK_YEARS_RUN.md`, the old
60-day profile); a run's target box reads the market's days and never the portfolio's result (`../../common/
target_box.md`); the category is in a census, not in any result. Three readings made apart cannot be crossed.

## Input
- **The portfolio version:** `../combine/portfolios/<v>/portfolio.json` (its strategies, weights, candidates).
- **The candidates' common records:** each strategy's chart file `04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz`
  (position and value per coin and day) and result `../common_record/<run>/<id>.json`; the 25 portfolio coins, the 32
  windows of `04_backtest/windows/research_2016.json`.
- **The regime per coin-day:** `../../common/regime.py` (`coin_regime`) on each coin's daily file, as the box reader.
- **Each idea's category:** its `<id>_category.json`, or the same function on its stored config
  (`../../common/idea_category_record.md`, proposed).
- **The supply:** every tested idea's verdicts (step 5, step 6; `run_idea/*/table.json`), the register
  (`../ideas_similarities_check/register/books.json`), the regime map's placement rule (`../../common/regime.md`).

## Output
One analysis per portfolio version, `portfolio_analysis/<v>/` (Storage), with six parts:
1. **By period:** each window's return, sum of daily returns, compounding gap, holding's return, active return,
   deepest fall, coin-days; the weak windows and weak stretches by the rule (`../../common/period.md`).
2. **By box:** the contribution (`../../common/contribution.md`) of each of the 12 boxes, plus "no box" and "no
   position at the close", over all windows and over the weak windows.
3. **By category:** the contribution by source of return and by horizon (the two questions that went with results in
   B21, `../../runs/B21_RUN.md`), first; information, compared with, method, and the signal's form shown after.
4. **The crossings:** period x box, period x category, box x category. Each cell: the contribution, the number of
   strategies with a contribution, the share of the portfolio's coin-days.
5. **The supply beside the need:** for the same box and box x category cells, the ideas tried, confirmed, paying (the
   candidates) and in the portfolio, so that an empty cell is told apart from a cell tried and failed.
6. **The direction** (`../../common/direction.md`, proposed): one recommended target (a box, and the kinds of idea tied
   at the top inside it), its counts and its reason in one line, and the ranked list behind it.

## What an analysis is
**An analysis is the portfolio version's result taken apart, by rules fixed before it is read, into parts that add
up to the whole: by window, by box, by kind of idea; set beside what the research has supplied in each; ending in one
recommended target for the next run.** Standard practice: **performance attribution** (contribution to return) with
**sub-period analysis** and the **drawdown**, the reading a portfolio manager makes before deciding where to add.
- **It records and recommends; it adds no gate.** No version, strategy or run is refused or chosen by it, except the
  box `run_brief --target-box auto` reads from its direction (the one rule, `direction.md`).
- **Parts add up:** every coin-day's contribution is in exactly one group of each grouping; the groups sum to the
  portfolio's sum of daily returns.

## The fields (each part's file; three lines each)
1. **`periods.csv`**: one row per window (w1 to w32): return, sum, gap, holding, active, deepest fall, coin-days, weak,
   stretch.
   - For: where in time the portfolio does not earn.
   - Used by: the direction (the need's days), the operator.
   - Without it: weak years named by hand, as before.
2. **`contributions.csv`**: one row per window x strategy x box (its source of return and horizon as columns): the
   contribution and coin-days. Every other table is a sum of it.
   - For: one source for every crossing, so that they cannot disagree.
   - Used by: the analysis's tables, any later reading.
   - Without it: each crossing recomputed apart, and their totals drift.
3. **`supply.csv`**: one row per box x source of return x horizon: tried, confirmed, paying, in the portfolio (named
   exactly; those of a wider regime and those of no regime counted apart, as the regime map counts them).
   - For: an empty cell told apart from a cell tried and failed.
   - Used by: the direction, the operator.
   - Without it: "nobody earns here" cannot say whether anybody tried.
4. **`direction.json`**: the recommended box, the kinds of idea tied inside it, the twelve boxes' table (need, supply,
   score), the weak windows the need was read on.
   - For: the next run's target, by rule.
   - Used by: `run_brief --target-box auto` (`target_box.py`).
   - Without it: the target ignores where the portfolio does not earn.
5. **`analysis.md`**: the six parts as tables, a reading order (below), and the counts beside every cell.
   - For: the operator's reading.
   - Used by: the operator, the run's reading (`../../runs/NIGHT_RULES.md`).
   - Without it: CSV files nobody reads.

## Storage and naming
```
orchestration/portfolio_analysis/
  card.md
  helper/analyse_portfolio.py        (when built) the analysis of one version; test_analyse_portfolio.py
  <v>/analysis.md, periods.csv, contributions.csv, supply.csv, direction.json
  INDEX.md                           one line per version: weak windows (by number), the direction, the gap
```
Small enough to commit (`contributions.csv`: 32 windows x 11 strategies x 14 box groups at most, about 5,000 rows).
The file holds no date and no commit: the same version and records give the same files. Called by
`../combine/helper/update.py` right after a new version, and by hand: `analyse_portfolio.py VERSION`.

## The AI
None: every part is a sum over records by fixed rules. The reading of `analysis.md` is the operator's (and a run's
reading's), not a model call.

## Reading order, and thin cells
The cells get thin: 12 boxes, 9 sources of return, 4 horizons and 32 windows against 11 strategies (v6) that, by B21,
are nearly all trend or reversal, on a days or weeks horizon. So the analysis is read, and printed, in a fixed order:
1. **Weak windows against the other windows (two groups) x box**: every coin-day has a box whatever the strategies, so
   this is the least thin crossing, and the need is read there.
2. **Box x source of return, then box x horizon**, over all windows and over the weak ones.
3. **Window by window** (period x box, period x category) last: 32 rows, for the stretch's shape.
Every cell shows its strategies and coin-days; no cell is hidden or marked for its size (no threshold): a cell of one
strategy says one strategy.

## Quality criteria
- The contributions of every grouping add up to the portfolio's sum of daily returns (to the float).
- The portfolio's daily returns rebuilt here equal those of `combine` for the version (the same function, imported).
- The same version gives the same files.
- No number chosen after reading a result: 0 for a weak window, the score's form, the reading order are fixed here.

## Fixed inputs for the iterations
Version v6 on its common records (11 strategies, 133 candidates, 55,782 coin-days); the census's 1,474 ideas
(`../../topics/57_review/b21/ideas.csv`).

## Variants compared
None proposed: the period's rule and the need's days have options, listed in topic 59 for the operator.

## Who judges the output
The operator; the proof below, by code.

## Done when (the proof it will need when built; written now, not run)
1. **Weak windows found by the rule:** on v6, the rule finds the weak windows by itself, and they must include
   windows of 2022 (w19 to w21), 2025 (w28 to w30) and 2026 (w31, w32), the years topic 57 named by hand. What is
   known now: 2025's year is -1.7 %, 2026's +0.8 %, 2022's +6.7 % (`../combine/additions/night11.md`), so a weak 2022
   window is not certain. **If a year has no weak window, the rule is not moved to find one** (that would be a bar
   chosen from results): the reading reports it, with the year's windows and their falls, and says what it means
   (2022 earned, carried by falling agitated, +8.1 points, `../../runs/WEAK_YEARS_RUN.md`).
2. **Contributions add up:** on v6, the sum over every grouping equals the sum of the version's daily returns to
   1e-12; chained, the daily returns give `measures.json`'s yearly return (0.2096) and Sharpe (1.914) to their
   rounding; the gap (chained minus sum) is printed per window and for the whole period.
3. **The recorded category equals the census:** for the 1,474 ideas of `ideas.csv`, `idea_category.py` on their
   stored configs gives the same value for every question and the signal's form, 0 differences; and a plan written by
   step 3 after the change carries a category file equal to it.
4. **The direction keeps today's rule where nothing changed:** with every window counted as the need's days,
   `direction.json`'s box equals `target_box.py auto`'s today, on the same files.
5. Tests on hand-made records (two strategies, two coins, known boxes and categories): every part's numbers by hand.

## Open (for the operator): topic 59, "Open points".

## What this function does not do
It does not build, judge or change a portfolio version; admit or drop a strategy; write a brief or an idea; read the
final coins; or rule which kind of idea a run must write.
