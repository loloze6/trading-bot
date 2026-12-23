# Plan: a start that knows its open trades

(Asked by the operator, 2026-12-23: "Yes, write the plan covering both cases". Status: **a plan, nothing built**; the build
is the operator's go. It takes up the option parked in `02_stop_restart.md`, "resume by replaying every candle".)

## Business objective, one question
**When the bot starts, the same version again or a new one, does it hold what its strategies would be holding if they had never stopped?**

## The words
- **Open trade**: a position a strategy bought on an earlier day and still holds, by its forecast or by its holding time.
- **Start of the records**: the date from which a strategy's own book decides. Before it, prices only fill the indicators.
- **Replay start**: a start whose records begin some days *before* the launch. The bot decides those days again on past
  prices, sending no order, so it arrives at the launch with its open trades, their size and their end dates.

## Today, measured
The records start at the launch, so every book starts empty. On 2026-12-21 (`06_live.md`, run log): 98 positions held,
**63 lost (134 USD of 196)**, confirmed by the host's own orders. The trades kept only by their holding time do not come back;
the others are sold in the first hour and bought again at their next decision. The nightly proof cannot see it.

## The two cases
| | Today | With a replay start |
|---|---|---|
| **1. The same version starts again** (update, reboot, crash) | starts empty; trades held by their holding time are lost | the same positions, sizes and end dates; the first hour trades only the difference with the account |
| **2. A new version replaces the old one** (v8 to v28) | the old positions are sold; the new version fills up trade by trade | the new version replays **its own** past decisions; the account moves from the old positions to the new ones by the difference. The old version's holding times are dropped |

Example, case 2: v8 holds SHIB at size 10; the new version, replayed, would hold 11. The first hour buys 1.

## The rule proposed: one for both cases
**Every start replays the last 30 days.** No state to save, nothing to choose at a restart, the same code in both cases.
30 days is twice the longest holding time in use (v8: 7 days; v28: 15 days). The start is refused if a strategy holds for more
than 15 days, until the 30 is raised.
**Starting empty stays possible** by an explicit setting, for a start after the safety stop, or if the operator prefers it.

## Does it work? Tried off the host, no code changed
The restart of 2026-12-21, v8's 15 strategies on 24 coins (360 books), Kraken's recorded prices, against the same bot never stopped:
| Records start | Same position at 12-22 00:00 | Lost | Start-up, processor time |
|---|---|---|---|
| at the launch (today) | 286 of 360 | 63 (134 USD) | 1,451 s |
| 7 days before | 358 of 360 | 0 | 1,611 s |
| 14 days before | 360 of 360 | 0 | 1,802 s |
| **30 days before** | **360 of 360** | **0** | 1,535 s |
| at the run's first start (12-09) | 360 of 360, difference exactly 0 | 0 | 1,643 s |

- "Same" at 14 and 30 days: within 0.000004 of a book. At 7 days, 2 books have another size.
- **Start-up time:** +6 % for 30 days here, inside the noise of a shared machine (the 14 days took longer than the 30). Loading the
  past prices is nearly all of it. The host's own time: to be measured.
- **v28** (36 strategies, 864 books, launch 2026-12-23 00:00): 30 days before and 60 days before give the **same position on 864 of 864**.
  30 is enough for it too.
- **Starting v28 empty instead,** on average over 15 start dates from 2026-09-20 to 11-29 (the bot's own holding rule replayed on the rehearsal's
  recorded forecasts; checked: 99.9 % of 636,456 bars equal the records):

  | Days after an empty start | 1 | 2 | 3 | 7 | 14 | 16 |
  |---|---|---|---|---|---|---|
  | Share of the coins' positions missing | 46 % | 20 % | 16 % | 7 % | 6 % | 2 % |
- Scripts and figures: `06_live/restart_replay_try.py`, `restart_replay_try.json`.

## What would change
| # | Change | Where | Size |
|---|---|---|---|
| 1 | The records' start: 30 days before the launch, or the launch when the setting says "empty"; written in `session.json` | `live/portfolio_paper.py`, `launch` | small: it already starts from a date, today always the launch |
| 2 | A portfolio on the joined prices (v28): its history file 30 days longer; today it holds just what a start at the launch needs, and a shorter history is used without a word: refused instead | `live/tools/warm_up_history.py`, `live/candles.py` | small |
| 3 | The report and P3 count only the days traded with real money, not the replayed ones. From the code they already keep only the account's days: to be proven | `live/tools/run_report.py`, `live/proof/portfolio_proof.py` | none expected |
| 4 | The setting in the service and the cards' texts on `stop_keep` | `deploy/trading_bot/`, `02_stop_restart.md`, `06_live.md` | small |

Unchanged: the strategies, the sizes, the orders, the safety stop, the alerts. `backtest` and `mock` do not use this start.

## How it is proven, before the operator's go to merge
1. "Empty" gives today's files, byte for byte (the fixed paper and live runs).
2. A live run on the fake Kraken, stopped in the middle and started again: every book equal to the run never stopped; the first hour sends no order
   beyond rounding and the change of the account's total.
3. The nightly check on such a session: 360 of 360 (864 for v28).
4. v8 to v28 on the fake Kraken: the first hour's orders are the difference between the two versions, coin by coin.
5. The report and P3 give the same figures for the same real days.

**Effort:** the code is small; the proofs are most of the work, about half a day of runs here. No operator time until the go.

## Risks
| Risk | How much | What limits it |
|---|---|---|
| The bot joins trades already under way, at today's price: part of their gain or loss is behind them | not measured; the tested results are those of a portfolio always in its trades | the same positions as a portfolio that had always run |
| A larger first hour at a version change | the fee on what changes, 9.5 bps: 0.10 USD per 100 USD traded | the exact list is shown before the switch |
| A fault gives a wrong position at the start | the whole book | proofs 2 to 4; the nightly check the same night; the cap (3 x) and the safety stop |
| A strategy's code was changed: the replay decides with the new code | the positions follow the new code | what is wanted; said in the update's notes |
| A longer start leaves positions unwatched longer, with `stop_keep` | a few minutes expected | measured on the host at the first use |

A reboot or a normal stop still sells everything first; the replay start buys it back in the first hour: about 0.33 USD at
today's size (172 USD, two trades at 9.5 bps). With `stop_keep` before a planned reboot: close to nothing.

## When
**Built now, put on the server only with the switch to the new version:** one restart instead of two. Until then v8 runs as it
is and the server is not restarted without need. It does not touch the code test 5 is judging (mock and its proof).

## Decisions for the operator
| # | Decision | Recommended |
|---|---|---|
| 1 | Build it? | yes, before the switch |
| 2 | At a restart of the same version: take the open trades back? | yes, always |
| 3 | At the switch: the new version starts invested, or empty? | invested; the list of orders and their cost shown first |
| 4 | After a safety stop: the next run starts empty or invested? | empty: that start is a fresh decision |
