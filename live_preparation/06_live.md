# Stage 6: live, small money, closely watched

(`00_plan.md`, stage 6. Words: `03_operations.md` (a run, a start, a clean stop, a hard stop), `03_live_mode.md`
(the trading key, an order, a fill), `03_safety_stop.md`, `04_hosting.md` (the host, the service, `status`, the alert).)
Status: **specification in discussion with the operator, decision by decision** (started 2026-12-08). Nothing built.

## Business objective, one question
**Does the bot, trading the final portfolio with the account's real money, send the orders it computes, get them
filled as the research assumed, and earn within the range the research expects, with the operator told at once when
something is broken and able to stop it in a minute?**

## The words
| Word | Meaning |
|---|---|
| **The live run** | the run on the host in mode `live`: the same bot as `paper`, plus one step: each hour's orders are sent to Kraken (`03_live_mode.md`) |
| **The trading key** | a Kraken Futures API key allowed to trade, **never to withdraw**, restricted to the host's address; it replaces the read-only key |
| **The final portfolio** | the portfolio file the design session builds from the operator's choices (the coins, the accepted fall): what trades |
| **Expected range** | the research's results for the final portfolio over stretches of the same length (how often such a stretch loses, its typical return and worst fall), given by the design session |
| **Broken** | the bot does not do what it is built to do (an order not sent or refused hour after hour, a position far from its target, a cycle missing, a decision different from the backtest's): stop at once |
| **A bad stretch** | the bot does what it is built to do and the money falls within the expected range: carry on; the fall alerts (20 %, 30 %) and the safety stop (40 %) are its limits |

## Today (2026-12-08, measured)
| Piece | State |
|---|---|
| `live` mode | built and tested on a fake Kraken (`03_live_mode.md`, tests A to E); **no real order ever sent** |
| The host | netcup, running `paper` on `v8_20coins_sized` since 2026-12-08; the connectivity run passed (`04_hosting.md`: replay 300 of 300) |
| The service | passes `--mode ${MODE}` and **never `--orders on`**: with `MODE=live` the bot refuses to start (`deploy/trading_bot/trading-bot.service`) |
| The key on the host | read only, restricted to the host's IPv4 |
| The account | about 538 USD; margin mode cross on every market (`leveragePreferences: []`); no open position |
| Alerts | liveness (healthchecks.io, D7 of stage 4); falls of 20 % and 30 % by email (topic 70, tested end to end 2026-12-08) |
| Safety | the safety stop at 40 % below the highest value; the leverage cap at 3 (from the final file) |
| The final portfolio | **`trading-bot/portfolios/v8_24coins/`** (2026-12-08, master `498e2eb7722`): v8's 15 strategies on the 24 tested coins the operator chose; size 0.9357, `stop_fall` 0.4, `max_leverage` 3 |
| Stage 5 (the mock) | decided by the operator in the design session: 2026-09-01 to the day before the run (about 98 days), 538 USD, `v8_24coins`, one standard report tool (reused here, L6), pass = the replay proof identical with the profit read against an expected range; run on the host with one worker; its launch sheet to come |
| Not known | Kraken's real replies to an order (what it reports for a market order); a minimum order value per coin besides the step |

## The decisions (one recommendation each; the operator decides)
| # | Decision | Recommendation | Status |
|---|---|---|---|
| L1 | The money | the account as it is (about 538 USD), at the final file's sizing; no extra reduction | to discuss |
| L2 | The trading key | a new key: trade yes, withdraw no, restricted to the host's IPv4; it replaces the read-only key in `kraken.env`; the read-only key deleted at Kraken | to discuss |
| L3 | The switch to `live` on the host | the same service; `run.env` gets `MODE=live` and one explicit line `ORDERS=on` (absent: the bot cannot send); a small change of the unit and the runbook | to discuss |
| L4 | What must be true before the first order | the final file's 1-day `paper` on the host with its replay proof PASS; stage 5's mock read; Kraken's minimum order values measured; the account flat; the operator present | to discuss |
| L5 | The first hours | started by the operator at a chosen time, watched: the first cycle's orders sent equal the orders computed, each fill recorded, every position within half a step of its target | to discuss |
| L6 | The daily check | `status` plus a daily report of the live account against the expected range (stage 5's report tool, reused); 2 minutes | to discuss |
| L7 | Stop by hand | any sign of *broken* (see the words): `systemctl stop` (a clean stop closes every position); a bad stretch: no action, the alerts and the safety stop are the limits | to discuss |
| L8 | Changing what trades | a new portfolio only after its own final test and a 1-day `paper` on the host; the switch is a clean stop and a new run (`03_operations.md`, cases 6 and 7) | to discuss |
| L9 | The end of "closely watched" | 4 weeks, then a review against the expected range: carry on as is, change the size, or stop | to discuss |

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| | | | |
