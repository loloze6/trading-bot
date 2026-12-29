# Step card 6: Profitability (2026-11-11)

## Business objective, one question
Is this backtest's book profitable enough?

**Establish whether the book a backtest traded pays, after the backtest's own costs, against its risk and steadily over time, by one rule fixed in advance and applied the same way to every backtest.**

## Input
One backtest record.
It may read the record's regime measures (`run.md`'s last section, `regime_measures.json`; `../common/regime.md`): they
add no gate and no verdict. It reads the regime the idea names from the plan the record links (its `Regime:` line),
and each coin's regime from the record's columns (`regime_trend`, `regime_agitation`, written by step 4;
`../common/regime.md`, the regime's contract): a day's regime is the columns at the day's last bar; it never computes
a regime (until 2026-11-30 it computed it from the coin's daily price file). A record made before then gets the columns
in memory by step 4's own calculation (`common/regime.py`, `with_columns`).

## Output
One profitability check per backtest: **profitable enough** or **not profitable enough**, with the evidence.

## What a profitability check is
**A profitability check is the answer, by one rule fixed before any backtest is checked and the same for every backtest, to whether the book the backtest traded pays after the backtest's own costs, against its risk, and steadily over time.**

- **On the days of its regime** (A18, operator 2026-11-30; topic 58): a strategy is judged where its idea says it acts,
  the days its coins are in the regime the idea names (`../common/regime.md`); an idea that names none, every day. Whether
  the whole earns all year is the portfolio's question, on calendar days.
- **The book is what the backtest traded:** its value after each rebalance and its fees, on every coin and window it ran. Nothing is added to it, such as sizing or risk control.
- **It calculates; it rebuilds nothing.** The book's value, the trades and the prices are read from the record. No trade is rebuilt and no cost is computed: the costs are the backtest's own.
- **One rule for every backtest,** in one file, written before any check and never moved after seeing one.

## The fields of a check
**In `check.md`:**
1. **status** (header): profitable enough, or not profitable enough.
   - For: the answer.
   - Used by: the operator.
   - Without it: no answer.
2. **backtest and data** (header, copied by code): the record's name, its coins, bar size and period.
   - For: what was checked.
   - Used by: the operator.
   - Without it: a check cannot be traced to its backtest.
3. **The five measures of the rule:** for each, its value, the rule, and passed or not; read on the days of the regime.
   - **Sharpe:** the book's gain against its ups and downs.
   - **Sharpe minus holding's Sharpe:** better than simply holding the same coins.
   - **Lowest Sharpe with one window left out:** not carried by one period.
   - **Calmar:** the yearly return against the deepest fall; per year spent in the regime, the fall on the same days
     chained (`../common/measures.md`).
   - **Trades per day:** per day of the regime; the book trades often enough to be judged (per day, not per bar, since 2026-11-18: the same
     on daily bars, and the same meaning on any bar size). Proof: step 6 rerun on all 174 records: 173 identical; the one hourly
     record's trades per day changed, its status not.
   - For: the evidence, measure by measure.
   - Used by: the rule, the operator.
   - Without it: a bare word nobody can check.
4. **Informative measures** (operator, 2026-11-22; `common/measures.md`): the **daily standard deviation** (how much the book's value
   typically moves in a day; the one inside the Sharpe) and the **yearly return** (how much it makes a year, compounded;
   Calmar's numerator), with the number of years it covers; the **mean daily return on days in a position** (no longer a
   bar since A18: it scales with the size of the position); the **days of the regime**, as a share of the coins' days,
   and the **number of separate periods** of the regime (no bar, no wording: shown for every result).
   - For: two books with the same Sharpe can differ in size; the yearly return is what an investor reads first, and per
     year it compares books tested over different lengths (a total over the period would not).
   - Used by: the operator, and the combining of books (topic 44).
   - Without it: the size of a book's moves and its yearly gain are hidden inside the Sharpe and the Calmar.
5. **Decided by:** "every measure passed", or the measures that failed.
   - For: the answer can be challenged.
   - Used by: the operator.
   - Without it: no way to see what failed.

**Next to it:** `result.json` (the status, the five measures, "decided by" and the informative measures, for code), and the **index line** (`INDEX.md`): `<backtest>: profitable enough | not profitable enough [Sharpe; Sharpe minus holding's; Calmar]`, or `<backtest>: not checked: <why>` (no window ran, or the record is incomplete or out of date: `../04_backtest/card.md`, "A complete record").

## The rule (`helper/rule.yaml`)
**Profitable enough** when all five measures pass; otherwise **not profitable enough**. The values are those of the old pipeline's profit bars, without its deflated Sharpe and its drawdown ceiling.

| Measure | Value | Passes |
|---|---|---|
| Sharpe | 0 | strictly above |
| Sharpe minus holding's Sharpe | 0 | strictly above |
| Lowest Sharpe, one window left out | 0 | strictly above |
| Calmar | 0.75 | strictly above |
| Trades per day | 1 % (one trade per 100 days) | at least |

The mean daily return on days in a position had a bar of 0.05 % a day until A18 (2026-11-30); it is now information.
Of the 1,501 stored step 6 results, 12 failed that bar alone: they would pass under the rule of five.

**Definitions, the same for every backtest** (the same as the workflow's shared definitions, `../common/measures.md`):
- **The days of the regime:** for each coin, the days of the record the coin is in the idea's regime (none named: every
  day), by the record's columns at the day's last bar. A day of the regime carries the return from its close to the next close. Every measure below is read on them.
- **The book of one coin in one window:** the backtest's value after each rebalance and its fees, at the last bar of each day. Daily returns stay inside a window.
- **The backtest's book:** all its coins together, equal weight: each day, the mean of the daily returns of the coins in
  the regime that day; a day with none is not a day of the book. **Holding:** the same, from the coins' closing prices.
- **Sharpe:** the mean of all daily returns over their standard deviation, times √365.
- **Calmar:** the yearly return of the daily returns chained in window order (365 days of the book = one year), over
  the deepest fall of that chain. On the days of a regime the chain joins days that are not next to each other.
- **Mean daily return, on days in a position** (information): the mean of all the daily returns divided by the share of (coin, day) pairs in which the coin held a position (held into one of the day's bars, or traded on it): a day out of the market earns 0, so it is the mean over the days in a position (operator, 2026-11-22; Calmar stays on calendar days: on days in a position it is about Calmar divided by that share, rewarding time out of the market; topic 45).
- **Daily standard deviation**, **yearly return** and **days in a position** (informative measures): the standard deviation (ddof 1) of the daily returns; the
  same chain as Calmar, compounded to one year.
- **Trades:** the backtest's trades, minus those closed on a window's last bar (forced closes), per coin-day of the regime.

**On a portfolio** (the final test's report, `../orchestration/combine/card.md`, "The final test"; 2026-12-02): the
same five measures, the same rule file and the same function (`judge` in `helper/check_profitability.py`), on a
portfolio taken as one book. Its daily return is the portfolio's (`combine` rule 6: coin by coin the weighted sum of
its strategies' returns, then the mean over the coins of that day), on **every day** it has one (no regime: a
portfolio acts on every day; whether the whole earns all year is its question); holding: the same coins, equal
weight, on the same days, from the coins' daily files; the windows: those of `research_2016.json`, by number (one
number, one period, every coin); trades: every strategy's trades, a close forced on a window's last bar not counted,
over the portfolio's coin-days (a coin and a day on which at least one strategy has a return). It is computed and
shown; on a portfolio no step reads "profitable enough" as a decision.

## Storage and naming
```
06_profitability/
  card.md                        this card
  helper/
    rule.yaml                    the five measures' values
    check_profitability.py       one backtest record -> its check; adds the index line
    test_check_profitability.py  tests on hand-made records: numbers recomputed independently, both answers reached
  checks/                        created by the helper when it runs (default):
    INDEX.md                     one line per backtest
    REVIEW.md, run_log*.txt      once a real run has filled it
    <backtest>/                  check.md, result.json
  validation/reading.md          the reading of the exercise that validated this card
  full_data_run/, hourly_run/, validation_run/   the checks of named runs
```

## The AI
**None. The step is code only.** The rule is the same for every backtest, so no judgement is needed: plain code applies it the same way every time, at no cost.

**Checks in code:** a record with no window that ran is written as "not checked".

## Quality criteria on the check
- **Every number recomputes** from the backtest record and the rule file. Nothing else is read.
- **Nothing is rebuilt:** no trade, no cost, no backtest.
- **The rule is applied as written,** and "decided by" names the measures.
- **The same record gives the same check,** always.

## Fixed inputs for the iterations
- **Hand-made records** (in the tests): books built to pass, to lose, to fail on one bad window, and to trade too little.
- **Real records:** the full-data run (6 backtests: 6 coins, 24 windows) and the hourly run (10 backtests).

## Variants compared
None: there is no model to compare. Exercises 1 and 2 ran an earlier form of this step (an applicability gate, then the same rule on every backtest); exercise 3 runs this form, with the same numbers.

## Who judges the output
The operator: "given these numbers, would I trade this book?". The tests check the arithmetic.

## Done when
The tests pass, and on the real records every check's numbers are consistent with the record and every status follows the rule. Status: met by exercise 3 (`validation/reading.md`).

## To observe
- **Real books pass.** 569 index lines across the run folders read "profitable enough" (count of 2026-12-17).
- **Calmar fails most books.** A trend book fell 83 % at its worst over 8 years. Whether 0.75 is right for crypto is to be seen on more books.

- **"Sharpe minus holding's" in a falling regime** (topic 58): holding loses there, so the check is easy to pass; kept as
  it is, to be read by regime in the first run.

## What this step does not do
It does not rerun a backtest, rebuild trades or costs, change how the book trades, or judge the idea behind the book.
