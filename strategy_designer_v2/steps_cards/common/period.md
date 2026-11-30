# Period: the unit of time a portfolio's result is read in

(Shared definition. **Status: proposed 2026-11-30, for the operator's review; not in force.** Asked by the operator on
2026-11-30: "instead of having a fixed set of years, define properly ... a detailed analysis step of portfolio results
including time period analysis". Topic 59. Read by the portfolio's analysis (`orchestration/portfolio_analysis/card.md`,
proposed) and the run's direction (`direction.md`, proposed).)

## Business objective, one question
**In which stretches of time does the portfolio not earn, found by one rule rather than named by a person?**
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
  windows for a reader** ("w19 to w21, 2022"), never a unit a rule reads.
- **Where it differs from existing words:** a **period of a regime** (`regime.md`) is consecutive days of one coin in a
  regime; a period here is a window of the whole portfolio. The two are never mixed: this file always says "window".

## A window's result
The portfolio's daily returns in the window (`orchestration/combine/card.md`, rule 6: coin by coin the weighted sum of
its strategies' returns, then the mean over the coins of that day; after costs), read three ways:
| Measure | Standard name | Use |
|---|---|---|
| **The window's return:** its daily returns chained, (1 + r1) x ... x (1 + rn) - 1 | the sub-period return | the rule below |
| The sum of its daily returns | the arithmetic return | what the contributions add up to (`contribution.md`) |
| Holding's return on the same coin-days (`combine/card.md`, "Holding is one number") and the portfolio's minus holding's | the benchmark's return; the active return | information |
| The deepest fall inside the window (from a peak of the chained value to a later trough) | the drawdown | information |

## A weak window, a weak stretch
- **A weak window:** a window whose return is **at or under 0**. Why this rule: the operator's question is where the
  portfolio "does not earn"; 0 is the one bar that is not chosen from results.
- **A weak stretch:** consecutive weak windows (w20, w21 weak and w22 not: one stretch of two windows). A weak window
  alone is a stretch of one. Its return is its windows' returns chained.
- **What standard practice also reads, and why it is shown and not ruled:**
  - *Against holding* (the active return): holding's yearly return on the version's coin-days is +70 %, the portfolio's
    +21 % (v6, `measures.json`), so nearly every rising window would be "weak"; the rule would then point at earning
    more where the market rises, which is leverage, not research. Shown per window.
  - *The drawdown:* a window can end above 0 after a deep fall. Shown per window, with the deepest fall of the whole
    period and the windows it spans.
- **A window with no coin-day of the portfolio** (no strategy had a return) has no result: it is listed as "no
  coin-day", neither weak nor not.

## What this definition does not do
It does not say why a window is weak (the analysis's crossings do), nor change how a portfolio is built or judged
(steps 10 and 11 read the whole period, as today).
