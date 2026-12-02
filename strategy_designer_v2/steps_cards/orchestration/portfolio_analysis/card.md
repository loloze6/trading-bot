# portfolio_analysis: what the portfolio's result is made of, and where the next run should search

**Status: built 2026-11-30 (topic 59, B24; the operator's decisions of 2026-11-30; `../../runs/B24_BUILD_RUN.md`);
awaiting the designer's proof.** Function card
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
- **The regime per coin-day:** the record's columns `regime_trend` and `regime_agitation` at the day's last bar
  (`../../common/regime.md`, the regime's contract, rule 3; a record made before the contract: step 4's own calculation,
  in memory), read through the box reader (`boxes.day_regimes`); it computes none (2026-12-01, `../../runs/REPLAY_FOLLOWUP_RUN.md`).
- **Each idea's category:** its `<id>_category.json`, or the same function on its stored config
  (`../../common/idea_category_record.md`); for a book rerun in another run, the plan its common record names.
- **Step 6's rule:** `06_profitability/helper/rule.yaml` (its Sharpe and Calmar bars).
- **The supply's counts (visibility):** every tested idea (a backtest record, a step 5 verdict, a config: as the census B21 reads them), the register
  (`../ideas_similarities_check/register/books.json`), the regime map's placement rule (`../../common/regime.md`).
- **Holding per coin-day** (the direction's need): each coin's close-to-close return on the portfolio's coin-days
  (`../combine/helper/update.py`, `holding_coin_days`).

## Output
One analysis per portfolio version, `portfolio_analysis/<v>/` (Storage), with seven parts:
1. **By period:** each window's Sharpe and Calmar against step 6's bars (read from its rule), return, sum of daily
   returns, compounding gap, holding's return, Sharpe minus holding's, deepest fall, days; the weak windows and weak
   stretches by the rule (`../../common/period.md`); every window ranked from the weakest; the years as names.
2. **By box:** the contribution (`../../common/contribution.md`) of each of the 12 boxes, plus "no box" and "no
   position at the close", over all windows and over the weak windows; holding's mean daily return by regime beside.
3. **By category:** the contribution by source of return and by horizon (the two questions that went with results in
   B21, `../../runs/B21_RUN.md`), first; information, compared with, method, and the signal's form shown after.
4. **The crossings:** period x box, period x category, box x category. Each cell: the contribution, the number of
   strategies with a contribution, the share of the portfolio's coin-days.
5. **The supply beside the need:** for the same box and box x category cells, the ideas tried, confirmed, paying (the
   candidates) and in the portfolio, so that an empty cell is told apart from a cell tried and failed.
6. **The direction** (`../../common/direction.md`; by the money since 2026-12-02): one recommended target (a box,
   and for each of questions 2 and 4 the values tied at the top inside it), or none when no box has money left; its
   reason, the twelve boxes' need (a full position on the box's side, on the portfolio's coin-days there), supply (what
   the portfolio took there) and score (the money left), and the box with every window counted beside; beside the
   score, never in it, each box's need split by the later verdict of its label (held, late; since 2026-12-02).
7. **Regime or strategy** (since 2026-12-02; `../../common/regime.md`, "A label's later verdict"): each box's
   contribution split by whether the label it was made under held (the strategy's part) or was late (the regime's
   part), per element, ± one standard error by day, over every window and the weak ones; by window and box in
   `regime_or_strategy.csv`. Read after the fact: no rule of the analysis reads it.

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
1. **`periods.csv`**: one row per window (w1 to w32): days, return, sum, gap, Sharpe, Calmar, yearly, deepest fall,
   holding's return and Sharpe, Sharpe minus holding's, each check passed or not, weak, stretch.
   - For: where in time the portfolio does not earn.
   - Used by: the direction (the need's days), the operator.
   - Without it: weak years named by hand, as before.
2. **`contributions.csv.gz`**: one row per window x strategy x box (its source of return and horizon as columns): the
   contribution and coin-days. Every other table is a sum of it.
   - For: one source for every crossing, so that they cannot disagree.
   - Used by: the analysis's tables, any later reading.
   - Without it: each crossing recomputed apart, and their totals drift.
3. **`supply.csv`**: one row per box x question (source of return, horizon) x value: tried, confirmed, paying, in the
   portfolio (named exactly; the tried ideas naming no regime or of unknown side counted apart in `analysis.md`).
   - For: an empty cell told apart from a cell tried and failed.
   - Used by: the direction, the operator.
   - Without it: "nobody earns here" cannot say whether anybody tried.
4. **`direction.json`**: the recommended box (`regime` and `side`; both null, with `none` saying why, when no box
   has money left), the kinds of idea tied inside it with each cell's take, score and counts, the twelve boxes' table
   (need, supply, score, in points), the weak windows the need was read on, the box with every window counted.
   - For: the next run's target, by rule.
   - Used by: `run_brief --target-box auto` (`target_box.py`).
   - Without it: the target ignores where the portfolio does not earn.
5. **`regime_or_strategy.csv`** (since 2026-12-02): one row per window x box x element (trend, agitation, the box's
   label) x verdict (held, late, undetermined): net (points), coin-days, one standard error by day (a verdict with no coin-day: no row).
   - For: whether a box's result, in a window, is the regime's or the strategy's.
   - Used by: the operator, the run's reading; step 7 (proposed, reading one record with the same reader).
   - Without it: a loss at the regime's turns is read as a failed idea.
6. **`analysis.md`**: the seven parts as tables, a reading order (below), and the counts beside every cell.
   - For: the operator's reading.
   - Used by: the operator, the run's reading (`../../runs/NIGHT_RULES.md`).
   - Without it: CSV files nobody reads.

## Storage and naming
```
orchestration/portfolio_analysis/
  card.md
  helper/analyse_portfolio.py        (when built) the analysis of one version; test_analyse_portfolio.py
  helper/regime_or_strategy.py       the "regime or strategy" reader: a version or ONE backtest record (`--record`),
                                     split by the label's later verdict, the line for step 7; test_regime_or_strategy.py
  <v>/analysis.md, periods.csv, contributions.csv.gz, supply.csv, direction.json, regime_or_strategy.csv
  INDEX.md                           one line per version: weak windows (by number), the direction, the gap
```
Small enough to commit (`contributions.csv.gz`: one row per window x strategy x box group, 2,490 rows on v6).
The file holds no date and no commit: the same version and records give the same files. Called by
`../combine/helper/update.py` right after a new version, and by hand: `analyse_portfolio.py VERSION` (`--out DIR`
writes the analysis elsewhere, for a proof, and leaves `INDEX.md` alone).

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
Version v6 on its common records (11 strategies, 133 candidates, 55,782 coin-days; its weights as built); the
census's 1,474 ideas (`../../topics/57_review/b21/ideas.csv`); night 11's addition (`../combine/additions/night11.md`).

## Variants compared
None: the operator decided the options of topic 59 on 2026-11-30.

## Who judges the output
The operator; the proof below, by code.

## Done when (the proofs; `../../runs/B24_BUILD_RUN.md` gives each with its counts)
1. **Weak windows found by the rule** on v6, listed by number and year; said plainly whether they include windows of
   2022, 2025, 2026 (the years topic 57 named by hand); **the rule is not moved if they do not**. Result: w18 (2021),
   w28 and w30 (2025), w32 (2026); **no window of 2022 is weak** (its three windows pass Sharpe and Calmar).
2. **Contributions add up:** on v6 their sum equals the sum of the version's daily returns (difference 0.0 on 3,864
   days); chained, the daily returns give `measures.json`'s Sharpe 1.914 and yearly +21.0 %; the gap (chained minus
   sum: +442.8 points over the ten years) is printed.
3. **The recorded category equals the census:** 1,474 of 1,474 ideas, 7 fields each, 0 differences
   (`../../runs/b24_build/proof_category.py`).
4. **The direction keeps today's rule:** with every window counted, falling calm, long, as `target_box.py auto` today
   (`../../runs/b24_build/proof_direction.py`). **Replaced 2026-12-02** by the direction by the money
   (`../../runs/DIRECTION_BY_MONEY_BUILD_RUN.md`: v6, the one generation and v8 rerun; hand-made tests of the need, the
   supply, the score, the ties and the no-box case).
5. Tests on hand-made records (`helper/test_analyse_portfolio.py`): contributions add up and fall in the box of the
   previous close; a weak window by either check; stretches; the ranking; the supply and the direction.

## Open (for the operator)
Topic 59, "Status and next": the kinds of idea tie on every value when the box has no paying strategy (v6: all of
them), and 73 of the portfolio's 207 points are earned on coin-days whose regime is unknown ("no box").

## Regime or strategy: the reader (`helper/regime_or_strategy.py`, 2026-12-02)
**Business objective, one question: is a result's loss the regime's (its label was late) or the strategy's (its label
held)?** Definitions: `../../common/regime.md`, "A label's later verdict". Usable on a version (`--version v8`) and on
one backtest record (`--record RECORD`, the record alone as a portfolio of that strategy, weight 1), on every window or
some (`--windows 12,18`); prints one line per element, `--json` writes the parts, by box and by window. The analysis
calls the same functions (part 7, the need's split). **The line for step 7** (proposal, not built: step 7's prompts are
unchanged): `07_common/helper/analyse.py` would add the record's line to the material of the line's first call, beside
step 5's verdict and step 6's check, for the element the tested idea names (its trend, its agitation, or the box's label
when it names both; all three when it names none). Read after the fact: allowed to step 7, never to steps 3 to 6.

## What this function does not do
It does not build, judge or change a portfolio version; admit or drop a strategy; write a brief or an idea; read the
final coins; or rule which kind of idea a run must write.
