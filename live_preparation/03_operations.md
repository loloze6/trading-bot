# Operations: what happens to a running bot, case by case

(Stage 3, `03_bot_parameters.md`. Words: `02_slice.md`, `02_target_per_coin.md`, `02_stop_restart.md`.)
Status: **agreed and built** (the operator, 2026-12-04: "Please implement the changes then"): cases 2, 5 and 14
built with the safety stop (`03_safety_stop.md`); case 12 built with `live` mode (2026-12-04, `03_live_mode.md`); case 3's
automatic restart and alert built with hosting (stage 4, `04_hosting.md`). Since 2026-12-08, `stop_keep` (Open, below).

## Business objective, one question
**Whatever happens while the bot runs (a stop, a crash, a control, a change of setting or of portfolio), does the
operator know in advance what the bot does with the money, and can the bot never be left trading something nobody
decided?**

## The words
| Word | Meaning |
|---|---|
| **A run** | one launch file (`portfolio.json`: coins, strategies, weights, size, stop) traded under one name (`--run NAME`); its folder `live_runs/<NAME>/` keeps a copy of the file. A run never changes its file |
| **A start** | one process of the run, from its warm-up to its stop; a run has one or several starts (`session_NN/`) |
| **A clean stop** | the bot closes every position, then exits (`02_stop_restart.md`) |
| **A hard stop** | the process ends without closing (machine off, crash, killed): the positions stay open at Kraken |

## The one rule behind every case
**A start always begins flat and the bot always ends a clean stop flat.** So: any change of what is traded is a stop
and a new run; any interruption is a stop and a restart. No case keeps positions across a change of code, setting or
portfolio (but `stop_keep`, since 2026-12-08: Open, below). Cost: one round trip of fees each time, and a strategy in a bet stays out until its next bar re-enters it
(a daily strategy: up to a day). The research itself restarts flat every 4 months, so its results include this.

## The cases
| # | Case | What the bot does | Who acts | Status |
|---|---|---|---|---|
| 1 | **The operator stops the bot** (Ctrl+C) | clean stop: every coin closed, one market order each; the session's records end; `summary.md` says "Stopped: the records closed; the closing orders sent" (`paper`: "recorded, not sent") | the operator | built |
| 2 | **The host stops the bot** (a planned shutdown, a reboot, the service manager's stop: the signal `SIGTERM`) | the same clean stop as case 1 (`SIGTERM` takes Ctrl+C's path) | the host | built (2026-12-04) |
| 3 | **Hard stop** (power cut, crash, process killed) | positions stay open, unmanaged, until a restart. At the restart: warm-up, records flat, so the first cycle's targets are 0 and every position left open is closed; then trading resumes as the strategies decide | the host restarts the bot (stage 4: a service that restarts it); the operator is told (monitoring, stage 4) | built (the restart; the automatic restart and the alert with stage 4, `04_hosting.md`) |
| 4 | **Restart of the same run** (after 1, 2 or 3) | a new start: warm-up again, records flat, the scales set at once. Refused if the given `portfolio.json` differs from the run's copy | the operator or the host | built |
| 5 | **The safety stop triggers** (the account falls X % below its highest value) | clean stop, and the run is **marked stopped**: a restart of that run is refused; only a new run (a deliberate act by the operator) trades again | the bot; the operator decides what next | built (2026-12-04, `03_safety_stop.md`) |
| 6 | **Change a setting** (the size, the safety stop's X) | clean stop of the run, then a new run with the new file. The bot refuses to change a running run's file | the operator | built (the refusal); the procedure written here |
| 7 | **Change the portfolio** (another research version, a strategy or a coin added or removed) | the same as 6: clean stop, new portfolio folder (`live/tools/portfolio_from_research.py`), new run. Which version may replace the traded one is the research's rule (`00_plan.md`, to write before stage 6; not written yet) | the operator | built (the procedure); the replacement rule: `00_plan.md` |
| 8 | **New bot code** (a fix, a new feature) | clean stop, update the code, restart the **same** run: the code is not part of the run's file; each start records its code commit (`session.json`) | the operator | built |
| 9 | **The operator trades by hand on Kraken** (e.g. closes a position on the website) | the next hour the bot sees the difference with its target and trades it back (self-correcting rule, `02_execution.md`). To take a position out of the bot's hands, stop the bot first (case 1) | the operator | built (documented here) |
| 10 | **Money added or withdrawn** | the account's value is read every hour, the slices set from it at 00:00 UTC: the slices follow from the next 00:00; nothing else (but see Open, below) | the operator | built |
| 11 | **Kraken or the network down for some hours** | each hour: the candles missing are fetched at the next hour, nothing skipped; an order not sent or refused is sent again the next hour. A gap of more than a day on a coin: the backtest's gap rule (that coin's position closed until a new warm-up) | nobody: automatic | built |
| 12 | **An order refused or partly filled** (margin, a coin suspended) | the difference stays; the next hour sends it again | nobody; the operator if it repeats | built with `live` mode (2026-12-04, `03_live_mode.md`): recorded in `fills.csv`, counted, shown in `summary.md` |
| 13 | **One hour's cycle fails** (an error inside it) | recorded in the log (`trading-bot/logs/portfolio_<mode>.log`); the next hour runs normally and catches up | nobody; the operator if it repeats | built |
| 14 | **Two bots on the same account** (a run started twice by mistake, or two runs) | they would trade against each other's positions | the bot refuses | built (2026-12-04): a lock in the run folder (`run.lock`) refuses a second process of the same run; **one Kraken account per run** is an operating rule (two runs never share an account) |
| 15 | **A cycle longer than an hour** | the next cycle starts late and catches up | stage 4 measures it on the host | parked (`02_clock.md`; measured on the host: decisions 16 to 28 s after the hour, `04_hosting.md`, `06_live.md`) |

## What is to build, from this card
| What | Where | Status |
|---|---|---|
| `SIGTERM` handled as Ctrl+C (case 2) | `live/safety.py`, used by `paper` (and `live`) | built 2026-12-04 |
| The run marked stopped after the safety stop (case 5) | `03_safety_stop.md` | built 2026-12-04 |
| One process per run: a lock file (case 14) | `live/safety.py` | built 2026-12-04 |
| Orders refused or partly filled: recorded and shown (case 12) | `03_live_mode.md` | built 2026-12-04 |
| Automatic restart and alert (case 3) | stage 4, hosting | built (`trading-bot.service` `Restart=on-failure`; the liveness alert, `04_hosting.md` D7) |

## Parked
- Keeping positions across a restart (resume by replaying the candles): `02_stop_restart.md`, options not taken.
- Leaving one not-warmed pair out instead of refusing the run: `02_warm_up.md`.

## Open (found 2026-12-21)
- **`stop_keep`:** since 2026-12-08 (`06_live.md`, cases 1 to 3, the operator's decision) a planned change of code, size,
  strategy or coin may keep the positions (`deploy/trading_bot/stop_keep.sh`: the stop sends no closing order, the next
  start trades only the difference). The one rule above and cases 6 to 8 do not say so.
- **Case 10 and the safety stop disagree:** with a `stop_fall`, money withdrawn reads as a fall and can trip the safety
  stop; `03_safety_stop.md` says: stop the run, withdraw, start a new run.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | The cases and their rule (a start begins flat, a stop ends flat; any change is a new run); the three small builds | the operator | "Please implement the changes then" |
