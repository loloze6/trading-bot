# COMBINATION_PICTURE_LEAVE_ONE_OUT (2026-12-02): is each strategy useful to the portfolio, whatever it looks like alone? (written before the measure)

**The operator (2026-12-02):** "is a strategy useful to the portfolio, whatever it looks like alone? Settle 'useful
alone or useful together' with one number per strategy." No model call, no backtest: finished records read in memory
with the workflow's own functions (`orchestration/combine/helper/update.py`, `combine.py`, `addition.py`,
`orchestration/portfolio_analysis/helper/analyse_portfolio.py`), as `portfolio_rules_quick/rules.py` does. Nothing
written in `orchestration/combine/portfolios/` or `orchestration/portfolio_analysis/`; the workflow's code and cards
untouched. Files: `topics/57_review/combination_picture/leave_one_out/`. Two other sessions work on the same
candidates (portfolio variants; crowding per box): not done here.

## Purpose
One question: **for each strategy of the portfolio, does the portfolio do better with it than without it, at equal
risk, and does that answer match "confirmed and paying alone"?**

Why: step 2 of the combination admits a strategy by its own answers (step 5 confirmed, step 6 profitable enough);
v7 holds 19 strategies of 122 candidates. Whether each of them earns its place has never been measured. The operator's
point: since step 6 scores a strategy on its regime's days, "weak alone, useful together" should be rare.

## The words (defined before any number)
- **The two portfolios.** **v7**: `orchestration/combine/portfolios/v7/portfolio.json` (19 strategies, 122
  candidates), its weights as stored. **The strict one**: the same 122 candidates, kept only when their **common
  record** (`orchestration/common_record/<run>/<id>.json`) says step 5 **confirmed** and step 6 **profitable enough**
  (84 of 122), then rules 1 to 5 (`update.select`, rule 4 at the card's 0.6 on the days of the shared boxes).
- **(a) Removed alone:** the portfolio without the strategy, every other strategy at its weight unchanged (the money
  it had is left in cash). It answers: what does this strategy add to *this* portfolio?
- **(b) Removed and the rules rerun:** rules 1 to 5 on the candidates without it; another strategy may enter in its
  place (a strategy it had kept out by rule 4) and the weights may change. It answers: what would the *rules* give
  if this strategy did not exist? The strategies that enter or leave are named.
- **The measures** (`update.measure`, calendar days, the 25 portfolio coins, as v7's `measures.json`): Sharpe, worst
  fall, and the **yearly return at a 20 % worst fall** (every daily return multiplied by one scale so that the worst
  fall is 20 %; `update.at_fall`): the comparison at equal risk, because removing a strategy with its money left in
  cash lowers the risk by itself.
- **The one number per strategy: its usefulness** = the portfolio's yearly return at a 20 % worst fall **with** it
  minus **without** it, in (a). Positive: the portfolio is better with it.
- **Windows** (`common/period.md`): the 32 windows of `research_2016.json`, named w1 to w32 with their year. A window
  is **weak** by the analysis's rule (`analyse_portfolio.periods`: step 6's Sharpe or Calmar bar failed in the
  window). A **falling-market window**: holding the coins (equal weight, v7's coin-days) returns below -10 % in it,
  fixed once from v7's `periods.csv` (14 windows: w7 w8 w9 w12 w17 w18 w19 w20 w21 w23 w26 w28 w30 w31), the same
  set for every comparison.
- **Better with than without in a window:** the window's return of each portfolio at its own whole-period 20 %-fall
  scale (equal risk; `addition.measures`), with larger than without.
- **The noise bar, fixed now:** if a strategy changed nothing, "better with" would be a coin toss in each window:
  16 of 32 on average (± 2.8). **22 or more of 32** happens by chance less than 2.5 % of the time (binomial, one
  side); so does **10 or fewer**. Hence, for each strategy:
  - **helps**: better with in 22 or more windows;
  - **hurts**: better with in 10 or fewer;
  - **neutral**: 11 to 21 (the sign of its usefulness is shown, not read as a finding).
  A rough bar: windows are not independent draws, and 19 + n strategies are tested at once (about one in 20 crosses
  a 2.5 % bar by chance).
- **Alone** (its common record, the same one the portfolio uses): step 5's status, step 6's status, Sharpe and Calmar
  (step 6's measures), its **regime** (the regime its plan names, `Regime:` line; "none" for an idea naming no market),
  its side (the register's), its weight in the portfolio. **Paying alone** = step 5 confirmed and step 6 profitable
  enough.

Why this cannot leak: finished records read after the fact; the rules that build each portfolio read no result beyond
step 6's answer and the sign of a book's return in its boxes; the falling-window set is read from holding, not from
any strategy.

## Method
1. Rebuild v7 in memory by `update.select` on its 122 candidates; it must give v7's 19 strategies and weights, and
   `update.measure` v7's Sharpe 2.068 and +60.8 % at a 20 % fall (proof that the in-memory reading is the workflow's).
2. Build the strict portfolio by the same call on the 84.
3. For each strategy of each portfolio: (a) and (b), each measured; by window; weak windows; falling windows.
4. Tables; then the step back. Correlations of rule 4 cached in memory (the same function, read once per pair).

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| X1 | Most strategies (15 or more of 19 in v7) are **neutral** by the window count, whatever their usefulness | the helps / neutral / hurts counts | removing one strategy of weight 0.08 to 0.33 moves the portfolio less than the noise: a single strategy's place cannot be judged this way; only the large-weight ones can |
| X2 | A few (1 to 4) **help** clearly, mostly the largest weights or the only short strategies (falling calm short) | usefulness and window count of each | the portfolio rests on a few strategies; their loss is the risk to watch |
| X3 | One or two **hurt** | count of 10 or fewer windows, usefulness below 0 | a rule admits a strategy that costs the portfolio; which rule (2: return in its boxes above 0; 4: correlation) is to be read |
| X4 | In v7, the strategies **not paying alone** (by their common record) are mostly neutral or helping, not hurting; "weak alone, useful together" happens in 0 to 3 cases | the cross table alone x together | the operator's point holds: step 6 on the regime's days lets few useful strategies out (or in) wrongly |
| X5 | "Weak alone, useful together" is frequent (4 or more strategies not paying alone that help) | the same table | step 6's answer is a poor filter for the portfolio; admission by contribution would be a topic for the operator |
| X6 | (b) differs little from (a) for most strategies: a removed strategy's place is taken by a close relative | the strategies entering in (b) and the gap between (a) and (b) | the portfolio's quality is in the rules and the pool, not in any one strategy |
| X7 | The strict portfolio is about as good as v7 (within 5 points at a 20 % fall) | its measures beside v7's | the strategies not paying alone carry little |

## During the run

## Reading

## Step back

## Untested
