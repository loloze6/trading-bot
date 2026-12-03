# Operations: what happens to a running bot, case by case

(Stage 3, `03_bot_parameters.md`. Words: `02_slice.md`, `02_target_per_coin.md`, `02_stop_restart.md`.)
Status: **proposed, to approve by the operator** (2026-12-03). Most cases follow from stage 2's rules (marked
"built"); the others say what is to build and in which card.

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
portfolio. Cost: one round trip of fees each time, and a strategy in a bet stays out until its next bar re-enters it
(a daily strategy: up to a day). The research itself restarts flat every 4 months, so its results include this.

## The cases
| # | Case | What the bot does | Who acts | Status |
|---|---|---|---|---|
| 1 | **The operator stops the bot** (Ctrl+C) | clean stop: every coin closed, one market order each; the session's records end; `summary.md` says "stopped by the operator" | the operator | built |
| 2 | **The host stops the bot** (a planned shutdown, a reboot, the service manager's stop: the signal `SIGTERM`) | **today: a hard stop** (only Ctrl+C is caught). Proposed: the same clean stop as case 1 | the host | **to build** (small: catch `SIGTERM` like Ctrl+C) |
| 3 | **Hard stop** (power cut, crash, process killed) | positions stay open, unmanaged, until a restart. At the restart: warm-up, records flat, so the first cycle's targets are 0 and every position left open is closed; then trading resumes as the strategies decide | the host restarts the bot (stage 4: a service that restarts it); the operator is told (monitoring, stage 4) | built (the restart); restart and alert: stage 4 |
| 4 | **Restart of the same run** (after 1, 2 or 3) | a new start: warm-up again, records flat, the scales set at once. Refused if the given `portfolio.json` differs from the run's copy | the operator or the host | built |
| 5 | **The safety stop triggers** (the account falls X % below its highest value) | clean stop, and the run is **marked stopped**: a restart of that run is refused; only a new run (a deliberate act by the operator) trades again | the bot; the operator decides what next | **to build** (mechanism 2, `03_safety_stop.md`) |
| 6 | **Change a setting** (the size, the safety stop's X) | clean stop of the run, then a new run with the new file. The bot refuses to change a running run's file | the operator | built (the refusal); the procedure written here |
| 7 | **Change the portfolio** (another research version, a strategy or a coin added or removed) | the same as 6: clean stop, new portfolio folder (`live/tools/portfolio_from_research.py`), new run. Which version may replace the traded one is the research's rule (`00_plan.md`, to write before stage 6) | the operator | built (the procedure); the replacement rule: `00_plan.md` |
| 8 | **New bot code** (a fix, a new feature) | clean stop, update the code, restart the **same** run: the code is not part of the run's file; each start records its code commit (`session.json`) | the operator | built |
| 9 | **The operator trades by hand on Kraken** (e.g. closes a position on the website) | the next hour the bot sees the difference with its target and trades it back (self-correcting rule, `02_execution.md`). To take a position out of the bot's hands, stop the bot first (case 1) | the operator | built (documented here) |
| 10 | **Money added or withdrawn** | the account's value is read at 00:00 UTC: the slices follow from the next 00:00; nothing else | the operator | built |
| 11 | **Kraken or the network down for some hours** | each hour: the candles missing are fetched at the next hour, nothing skipped; an order not sent or refused is sent again the next hour. A gap of more than a day on a coin: the backtest's gap rule (that coin's position closed until a new warm-up) | nobody: automatic | built |
| 12 | **An order refused or partly filled** (margin, a coin suspended) | the difference stays; the next hour sends it again | nobody; the operator if it repeats | to build with `live` mode (mechanism 3, `03_live_mode.md`): recorded, counted, shown in `summary.md` |
| 13 | **One hour's cycle fails** (an error inside it) | recorded in `run.log`; the next hour runs normally and catches up | nobody; the operator if it repeats | built |
| 14 | **Two bots on the same account** (a run started twice by mistake, or two runs) | they would trade against each other's positions | the bot refuses | **to build** (small): a lock in the run folder refuses a second process of the same run; **one Kraken account per run** is an operating rule (two runs never share an account) |
| 15 | **A cycle longer than an hour** | the next cycle starts late and catches up | stage 4 measures it on the host | parked (`02_clock.md`) |

## What is to build, from this card
| What | Where | Size |
|---|---|---|
| `SIGTERM` handled as Ctrl+C (case 2), in `paper` and `live` | this card, with mechanism 2 | a few lines |
| The run marked stopped after the safety stop (case 5) | `03_safety_stop.md` | part of mechanism 2 |
| One process per run: a lock file (case 14) | this card, with mechanism 2 | a few lines |
| Orders refused or partly filled: recorded and shown (case 12) | `03_live_mode.md` | part of mechanism 3 |
| Automatic restart and alert (case 3) | stage 4, hosting | |

## Parked
- Keeping positions across a restart (resume by replaying the candles): `02_stop_restart.md`, options not taken.
- Leaving one not-warmed pair out instead of refusing the run: `02_warm_up.md`.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
