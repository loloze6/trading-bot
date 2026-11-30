# Period: the unit of time a portfolio's result is read in

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; the operator's decisions of 2026-11-30;
built, `runs/B24_BUILD_RUN.md`; awaiting the designer's proof).** Asked by the operator on 2026-11-30: "instead of
having a fixed set of years, define properly ... a detailed analysis step of portfolio results including time period
analysis"; "The 'period' notion should be standardized". Read by the portfolio's analysis
(`orchestration/portfolio_analysis/`), the run's direction (`direction.md`) and what a run adds to the portfolio
(`orchestration/combine/helper/addition.py`). The one calculation of a window's checks: step 6's
(`06_profitability/helper/check_profitability.py`, `sharpe`, `calmar_parts`).)

## Business objective, one question
**In which stretches of time does the portfolio not pay, found by one rule rather than named by a person?**
Why: the weak years were named by hand (2022, 2025, 2026: topic 57, `runs/WEAK_YEARS_RUN.md`); a set of years chosen
by looking is fixed once and goes stale, and a new weak stretch would be seen only if someone looked for it.

## What a period is
**A period is one of the workflow's windows: a 4-month block of dates, numbered w1 to w32 in the order of
`04_backtest/windows/research_2016.json`** (`data_use.md`, "Window"; the same `wK` as the common records,
`orchestration/common_record/card.md`). The standard practice it follows is **sub-period analysis**: a result is read
in equal, consecutive sub-periods, so that a good total cannot hide bad stretches.
- **Why the window and not the calendar year:** it is already the unit of every record (a return is never computed
  across two windows, `measures.md`); the data use's halves, step 6's "one window left out" and the common records are
  cut in windows; a year is 3 windows, so a weak stretch shorter than a year shows. **A year stays a way to name
  windows for a reader** ("w19 (2022)"; the year the window's first day is in), never a unit a rule reads.
- **Where it differs from existing words:** a **period of a regime** (`regime.md`) is consecutive days of one coin in a
  regime; a period here is a window of the whole portfolio. The two are never mixed: this file always says "window".

## A window's result
The portfolio's daily returns in the window (`orchestration/combine/card.md`, rule 6: coin by coin the weighted sum of
its strategies' returns, then the mean over the coins of that day; after costs), read as follows:
| Measure | Standard name | Use |
|---|---|---|
| **Sharpe** of the window's daily returns, and **Calmar** (their yearly return chained over the window, over their deepest fall), by step 6's formulas | risk-adjusted return; return over drawdown | **the rule below** |
| The window's return: its daily returns chained, (1 + r1) x ... x (1 + rn) - 1 | the sub-period return | shown |
| The sum of its daily returns | the arithmetic return | shown: what the contributions add up to (`contribution.md`); the gap to the chained return beside it |
| Holding's return on the same coin-days (`combine/card.md`, "Holding is one number"), its Sharpe, and the portfolio's Sharpe minus holding's | the benchmark; the active result | shown |
| The deepest fall inside the window | the drawdown | shown (it is inside Calmar) |

## A weak window, a weak stretch
- **A weak window:** a window where the portfolio does not pay **by the same logic as a strategy's profitability
  check, applied to the window** (the operator, 2026-11-30: "same logic than at run but applied for each window"):
  its Sharpe is not above step 6's Sharpe bar, **or** its Calmar is not above step 6's Calmar bar. The bars are **read
  from step 6's rule** (`06_profitability/helper/rule.yaml`, `sharpe_min` and `calmar_min`; 0 and 0.75 on
  2026-11-30), never copied or chosen here: a change of step 6's rule changes this one.
  - Step 6's checks that need several windows or the trades do not apply to one window: "the lowest Sharpe with one
    window left out" (one window has none to leave out) and "trades per day" (a portfolio's trades are its strategies',
    already judged by step 6 each). "Sharpe minus holding's" is shown, not ruled (holding's yearly return on the
    version's coin-days is about +70 % against the portfolio's +21 %, so nearly every rising window would fail it: the
    rule would then point at earning more where the market rises, which is leverage, not research).
  - Why not "return at or under 0" (proposed first): at 0, the return, Sharpe and Calmar have the same sign, so it
    added nothing; Calmar adds what it says: a window that gains little for its fall does not pay.
- **A weak stretch:** consecutive weak windows (w20, w21 weak and w22 not: one stretch of two windows). A weak window
  alone is a stretch of one.
- **Always, the ranked windows:** every analysis shows the windows ranked from the weakest to the strongest (the
  number of the two checks they pass, then their Sharpe), so the weakest are in front of the reader every time, with
  no second rule about how many.
- **No window weak:** nothing is weak; the ranking still shows the weakest first (`direction.md` then reads its need on
  every window, today's target-box rule).
- **A window with no coin-day of the portfolio** (no strategy had a return) has no result and no row.

## What this definition does not do
It does not say why a window is weak (the analysis's crossings do), nor change how a portfolio is built or judged
(steps 10 and 11 read the whole period, as before).
