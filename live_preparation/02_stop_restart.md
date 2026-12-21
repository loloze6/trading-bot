# Stop and restart: close, then start again flat

(Feature B.7 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_target_per_coin.md`,
`02_warm_up.md`, `02_execution.md`.)

## Business objective, one question
**When the bot stops (on purpose, a crash, the machine restarting) and starts again, what happens to the money, and
does the bot go on trading the portfolio the research tested?**

## Today (2026-12-03)
- The research's backtest: every 4-month window starts **flat**, with a fresh strategy and a fresh 1,000 USD, and every
  position is **closed** at the window's end (`BacktestEngine._end_of_backtest` → `TradingBot.stop`). The research's
  results already contain a restart from flat every 4 months (32 times on 2016 to 2026).
- The live branch (removed 2026-12-04): a stop closes its record's position (operator 2026-11-17: "close for security"); a restart warms up
  again and starts flat.

## What the bot holds
| What | Where it lives |
|---|---|
| each instance: the strategy's internal state, its record (cash, coins, last bet) | memory only |
| each record's scale for the day | memory only |
| the account's positions and total | `paper`, `live`: the exchange (survives anything); `backtest`, `mock`: the simulated exchange account |
| the candles fed | disk (`candles/<COIN>.csv`) |

## The rule (agreed)
- **At a stop:** every coin's position is closed (one market order per coin; in `backtest` and `mock`, in the simulated
  account; in `paper`, recorded and not sent; in `live`, the account read again and what is still open sent again, at
  most 3 times 30 s apart, `06_live.md` case 4). Except a stop marked by `stop_keep` (2026-12-08, Decisions): the
  closing orders recorded, not sent.
- **At a restart:** a new start like the first: warm up again (`02_warm_up.md`), every record starts flat at 1,000 USD,
  the total is read and the scales set at once (not waiting for 00:00), then the hourly cycle (`02_clock.md`).
- **A crash needs no special case:** after a crash the records restart flat, so at the first cycle every coin's target
  is 0 and the execution rule (`02_execution.md`) closes whatever the crash left open.
- **`paper`** reads the real account, like `live`, so nothing is saved for it (revised 2026-12-03, `02_modes.md`).
  **`backtest`** uses the restart rule at each window (`02_backtest_mode.md`); **`mock`** replays a fixed period.

**Cost of the rule:** one round trip of fees per restart; a strategy in a bet is out until its next bar re-enters it
(a daily strategy: up to a day).

## Options not taken (parked)
| Option | Why parked |
|---|---|
| Leave positions, resume by replaying every candle recorded since the run's first warm-up | exact (as if never stopped), but the replay grows with the run and it is more code; worth building if restarts turn out frequent (stage 4's connectivity run counts them) |
| Save the state to a file every hour and load it | a saved Python object breaks when the code changes; a second copy of the state to keep consistent |
| A stop that keeps positions open on purpose (e.g. a short update) | with the replay above, if ever; built 2026-12-08 without the replay (`stop_keep`, Decisions) |

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Close every position at a stop; start flat at a restart; a crash handled by the same rule | the operator | "Ok" (today's rule; the research restarts flat every window) |
| 2026-12-08 | Added for a planned change only: **stop and keep the positions** (`sudo stop_keep`): the stop closes the records but sends no closing order; the next start trades only target − held (`06_live.md`, cases 1 to 3). Every other stop, a reboot, a crash and the safety stop close as above. The replay option above stays parked | the operator, in the design session | "Agree, go for all" |
| 2026-12-03 | `paper`'s simulated exchange account saved every hour and read at restart; **dropped the same day**: `paper` reads the real account (`02_modes.md`) | the operator | "Ok" |
