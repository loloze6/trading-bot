# Records: what a run writes

(Feature B.8 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03.)

## Business objective, one question
**Can anyone audit any hour of a run, replay it through the backtest, compare it every day with what the research
expects, and see the bot's status at a glance?**

## Today
- The backtest writes, per coin and window, `bars.csv` (every bar: the decision chain's columns,
  `PortfolioStateTracker`), `trades.json`, `metrics.json`.
- The live branch writes `live_runs/<NAME>/`: `live_config.json`, `strategy_config.json`, `summary.md` (committed),
  `run.log`, and per start `session_NN/` with `session.json`, `candles.csv`, `local_book.csv` (the backtest's per-bar
  columns), `real_book.csv`, `local_trades.json`.

## The run folder (agreed): the live branch's, extended to many instances
```
live_runs/<NAME>/
  portfolio.json, strategies/    committed  the copies made at the first start (02_portfolio_config.md)
  summary.md                     committed  the status, rewritten every hour
  run.log                        local      the log, appended by every start
  run.lock                       local      while a process runs the run: its id (one process per run, 03_operations.md)
  highest.json, stopped.json     local      the safety stop: the account's highest value; the trip, if any (03_safety_stop.md)
  session_NN/                    local      one per start (each start is flat: 02_stop_restart.md)
    session.json                 the start: time, mode, code commit, total, each bar size's cut-off, each instance's warm-up
    candles/<COIN>.csv           every hourly candle fed, warm-up included (not in `backtest` mode: its input is
                                 the research's files, named in session.json)
    records/<strategy>/<COIN>/   each instance: record.csv, its per-bar record (byte for byte the engine's
                                 portfolio_states.csv), and local_trades.json, its trades
    scales.csv                   per day: the total, and per instance its record's value and its scale
    coins.csv                    per hour and coin: the target, the position before, the rounded difference, the
                                 order sent, its fill (quantity, price, fee), the rounding gap left
    account.csv                  per hour: the account's total
```

## Each file: for, used by, without it
| File | For | Used by | Without it |
|---|---|---|---|
| `session.json` | what exactly was started | the audit, the replay | a session could not be replayed as it ran |
| `candles/` | the exact input of every decision | the replay proof (B.9) | no proof that live decided as the backtest |
| `records/` | each instance's decisions, in the backtest's own columns | the replay proof (compared byte for byte), the reading of a strategy | a wrong decision could not be traced to its instance |
| `scales.csv`, `coins.csv` | how each coin's target was made and what was traded | the daily comparison (stage 6), the audit of an order | the step from decisions to orders could not be checked |
| `account.csv` | the account's path | the daily comparison with the research's expectation | no measure of the live result |
| `summary.md` | the status in one page: mode, start, number of instances, last cycle, total, each coin's target and position, today's orders, any order refused, any candle missing | the operator | the operator must read the files to know whether the bot is well |

**Committed:** only the portfolio's copies and `summary.md` (CLAUDE.md: records stay small); the session files stay
on the machine that runs the bot.

## Parked
- Funding paid per coin (from Kraken's account log; `01_funding_check.md`).
- A viewer (topic 14); notifications (topic 12).
- How long session files are kept.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | The run folder above, one session folder per start | the operator | "Yes" |
| 2026-12-03 | Committed: only the portfolio's copies and `summary.md` | the operator | "Yes" |
