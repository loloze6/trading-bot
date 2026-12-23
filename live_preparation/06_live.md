# Stage 6: live, small money, closely watched

(`00_plan.md`, stage 6. Words: `03_operations.md` (a run, a start, a clean stop, a hard stop), `03_live_mode.md`
(the trading key, an order, a fill), `03_safety_stop.md`, `04_hosting.md` (the host, the service, `status`, the alert).)
Status: **live since 2026-12-09** (the first real order 2026-12-09 17:00 UTC); "closely watched" until about 2026-01-06 (L9). The specification and its build: below.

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
| **Broken** | the bot does not do what it is built to do: any decision different from the replay (P1), an order the bot did not intend, an order refused hour after hour, a position far from its target, a cycle missing (the design session's reading): stop at once. The cap acting is *high exposure* and the safety stop acting a *big loss*, not broken (the operator, 2026-12-08: the alert categories below) |
| **A bad stretch** | the bot does what it is built to do (decisions identical to the replay) and the money falls within the expected range: carry on; the fall alerts (20 %, 30 %: the operator looks) and the safety stop (40 %: it acts) are its limits |

## Live now (2026-12-18, measured)
| What | State |
|---|---|
| The run | `live_v8_24coins` on the host (netcup), mode `live` with `--orders on`, since **2026-12-09 15:50 UTC**; one session, never restarted |
| The portfolio file it runs | **`trading-bot/portfolios/v8_24coins/portfolio.json`** (15 strategies on 24 coins; size 0.9357, `stop_fall` 0.4, `max_leverage` 3; master `4342b228232` on the host). Not `v8_20coins_sized`: that file was the host's paper run until 2026-12-09 |
| The money | **538.60 USD** at the start (Kraken Futures, cross margin; about 495 EUR at the ECB rate of 2026-12-09, 1.0880); no money added or taken out since |
| The first real order | **2026-12-09 17:00 UTC**: ALGOUSD +3, filled at 0.09676, fee 0.05 % (run log below) |
| On 2026-12-18 12:00 UTC | 212 cycles, 0 hours missing, every decision 18 to 28 s after its hour; account **539.74 USD** (+1.14, +0.21 %); positions on all 24 coins, about 0.09 × the account; the nightly replay proof 360 of 360 identical; no broken, no high exposure since the check's fix (2026-12-10). Open: SHIBUSD's order refused every hour since 2026-12-18 03:00 UTC: Kraken's minimum order value (below) |

## Before live (2026-12-08, measured)
| Piece | State |
|---|---|
| `live` mode | built and tested on a fake Kraken (`03_live_mode.md`, tests A to E); no real order sent before 2026-12-09 (see "Live now") |
| The host | netcup, running `paper` on `v8_20coins_sized` since 2026-12-08; the connectivity run passed (`04_hosting.md`: replay 300 of 300) |
| The service | passes `--mode ${MODE}` and **never `--orders on`**: with `MODE=live` the bot refuses to start (`deploy/trading_bot/trading-bot.service`) |
| The key on the host | read only, restricted to the host's IPv4 |
| The account | about 538 USD; margin mode cross on every market (`leveragePreferences: []`); no open position |
| Alerts | liveness (healthchecks.io, D7 of stage 4); falls of 20 % and 30 % by email (topic 70, tested end to end 2026-12-08) |
| Safety | the safety stop at 40 % below the highest value; the leverage cap at 3 (from the final file) |
| The final portfolio | **`trading-bot/portfolios/v8_24coins/`** (2026-12-08, master `498e2eb7722`): v8's 15 strategies on the 24 tested coins the operator chose; size 0.9357, `stop_fall` 0.4, `max_leverage` 3 |
| Stage 5 (the mock) | **done as a rehearsal** (`05_mock_paper_trading.md`; `strategy_designer_v2/steps_cards/runs/stage5_mock/rehearsal_report.md`): `v8_24coins`, 2026-09-01 to 2026-12-07, 538 USD, Kraken's real candles: P1 360 of 360 identical, P2 pass, P3 +15.03 % against +15.16 % (2 days over the daily tolerance, both the rounding at 538 USD); profit +66 USD (+12.4 %), Sharpe 2.8, worst fall 4.5 %; 52 min (31 of warm-up), 1.7 GB at most. **The operator counts it as stage 5: no mock on the host, no paper day on `v8_24coins` first** (the design session, 2026-12-08, "Go for all") |
| The report tool | `trading-bot/live/tools/run_report.py` (reads a run, writes `report.md`; `--expected` the expected range, `runs/stage5_mock/expected_range.json`) |
| The expected range (98 days, from 2022) | p10 −4.0 %, median +3.0 %, p90 +27.9 %; one stretch in three loses; median worst fall 5.4 % (the design session) |
| Kraken's margin for an EU retail account (public instruments list, 2026-12-08) | every one of the 24 coins: initial margin 10 %, maintenance 5 % (at most 10 × per position), except **GRT, which has no EU schedule** (its general one: 10 %); the leverage cap 3 stays well inside. No minimum order value in the list: the step is the only minimum known |
| Not known (2026-12-08) | Kraken's real replies to an order (since: no fee in the reply, 2026-12-09); a minimum order value per coin besides the step (since: **0.01 USD for every coin**, Kraken's "small order threshold", found live 2026-12-18) |

## The cases to cover before live (needs agreed with the operator, 2026-12-08)
What the operator must be able to do, or be told, while the bot trades real money. The needs, then the answers decided
(the operator in the design session, 2026-12-08: "Agree, go for all"), each written as a mechanism before it is built.

| # | Case | What happens today | The need | Agreed |
|---|---|---|---|---|
| 1 | **Change the max drawdown factor** (`size` in the portfolio file, `sizing.md` 4), e.g. 0.1 then the file's value | a new run: every position closed and reopened at the new size, fees on all of it | the bot carries on with the new factor; only the difference is traded | yes; before live |
| 2 | **Switch a strategy or a coin off or on** | a new run: everything closed and reopened | only that strategy or coin changes; the rest stays as it is | yes; before live |
| 3 | **Pause trading, or stop the bot (e.g. a new version with a bug fix), keeping the positions** | every stop closes every position; every start begins flat (`02_stop_restart.md`) | the positions stay open through the pause; the bot carries on from them, with no fees to reopen | yes; before live |
| 4 | **A stop that leaves positions open** (Kraken refuses or does not answer) | the closing orders are sent once, then the bot exits | the bot retries, then alerts (*broken*) | yes (the operator's answer); before live |
| 5 | **See past decisions during a run**: what each strategy wanted and its share of the profit, and the replay proof | per coin (`coins.csv`, `fills.csv`, the report): visible while it runs; per strategy and the proof: only after a stop (`record.csv` is written at the stop) | visible while the bot runs, with no stop | yes; before live |
| 6 | **Kraken's liquidation getting close** | nothing watches it; the cap (×3) only bounds what the bot asks for, at each hour | everything closed before Kraken liquidates; the cap stays as it is (it shrinks and keeps trading) | yes (the operator's answer); before live |

### The alerts, by category (agreed 2026-12-08)
| Category | Alert | What the bot does | Today |
|---|---|---|---|
| **Bot down** | no cycle for more than 90 min (liveness) | nothing: it is not running | exists (`04_hosting.md`, D7) |
| **Broken** | a position still open after a stop and its retries (case 4); the positions far from the bot's targets for hours in a row; a decision different from the engine in the daily replay proof (P1) | already stopped; keeps trading; keeps trading | built (below) |
| **High exposure** | the cap acted (the strategies wanted more than 3 times the account) | keeps trading, shrunk | built (below). Liquidation close: no alert, no guard (case 6, below) |
| **Big loss** | the fall reaches 20 %, then 30 %; the safety stop acted (40 % below the highest: closes everything, the run stops and cannot restart) | keeps trading; closes and stops | 20 % and 30 % exist (topic 70); the safety stop: a level 0.40 added to `HC_FALL_ALERTS` (no code) |

A position on a coin outside the portfolio is not alerted: the account belongs to the bot (a runbook rule).

### The answers (decided 2026-12-08)
**Cases 1, 2, 3: stop and keep the positions.**
- *What it is:* one explicit command, used only for a planned change: the bot stops **without** its closing orders; the
  operator changes what is needed (the max drawdown factor, a strategy or a coin, the code); the bot is started again. At
  its first hourly cycle every coin's order is its target minus the account's position, as at every hour (`02_execution.md`):
  only the difference is traded. A coin held but no longer in the portfolio has a target of 0: it is closed then.
- *Why it is enough:* it changes only the account's state at the start, never what the strategies decide (the warm-up
  fills their indicators and opens no trade). It is never worse in fees than today's close and reopen: a position the
  strategies do not hold at the first cycle is closed then, as the stop would have closed it; one they hold is kept.
- *How:* `deploy/trading_bot/stop_keep.sh` marks the run (a file `keep_positions` in the run folder) and stops the
  service; the stop that finds the mark closes the records as any stop does, sends no closing order, removes the mark
  and says so in `summary.md`. The same portfolio: start again on the same run (a new session). A changed portfolio: a
  new run name in `run.env` (`03_operations.md`: a run is one portfolio); its safety stop starts from the account's total
  at that start. The bot now reads every position on the account (not only its coins), so a coin left out is seen.
- *Unchanged:* a normal stop, a reboot, a crash and the safety stop close everything, as today.
- *Known and accepted:* from the stop until the first cycle after the warm-up (20 to 37 min on the host), the positions
  are held without being managed and the safety stop is not checked.

**Case 4: a stop that leaves positions open.**
- *What it is:* after its closing orders, the bot reads the account again; while a coin still holds a position (one
  step or more), it sends the closing orders again: at most **3 times, 30 seconds apart**. Still open after that: a bold
  line in `summary.md` and the *broken* alert. In `paper` no order is sent, so nothing is checked.
- The service may take up to **300 s** to stop (`TimeoutStopSec`, was 120): the closing orders, their 3 retries and
  their reads fit in it.

**Case 5: the decisions visible during the run.**
- *What it is:* each record (`records/<strategy>/<coin>/record.csv`) is written whenever it decides a new bar (the
  hourly ones every hour, the 4-hour ones every 4 hours, the daily ones at 00:00), not only at the stop, written whole
  then renamed (a reader never sees half a file). At the stop, as today, with the closing row.
- The replay proof (`live/proof/portfolio_proof.py RUN paper|replay`) then runs during the run, daily: on a session
  still running it compares every bar but the last (its position is still open: only a stop closes it, as the
  backtest's end does); on a stopped session (`stopped_utc` in `session.json`) every bar.

**The alerts *broken* and *high exposure*.**
- *What it is:* every hour and at the stop, the bot writes `alerts.json` in the run folder: the hour, and for each
  category the reasons that hold now (an empty list when none):
  - *broken:* "not flat after the stop" (case 4); "positions off target": the sum over the coins of |position − the
    previous hour's target| × price above **10 % of the account, 2 hours in a row** (`live` only: in `paper` no order is
    sent).
  - *high exposure:* "the cap acted" this hour.
- The host, every 15 minutes with the liveness signal (the same freshness rule as `fall.json`): for each category in
  `HC_ALERTS` (`broken=<address>,high_exposure=<address>` in `healthcheck.env`), "fail" when it has a reason, "success"
  otherwise; healthchecks.io emails when a check goes down and when it comes back.
- *Big loss:* the level 0.40 added to `HC_FALL_ALERTS`: it fails when the safety stop acts.

**The daily replay proof** (the operator, 2026-12-09: "Go for both").
- *What it is:* once a day, at 00:20 UTC (20 minutes after the 00:00 cycle, when no cycle writes), the host replays the
  run's decisions through the backtest engine (P1, `live/proof/portfolio_proof.py`'s replay); a decision different from
  the engine is *broken*: the broken email. Identical: no email; `status` shows the date and count of the last check.
- *Which sessions:* every session of the run until a check finds it stopped and identical: the running session every
  day, a session stopped since the last check once more, a session that differs every day (the alert stays until a
  check finds it identical). A check that cannot run (an error: a file missing, a copy failing) leaves the decisions
  unproven: *broken* too, with the error as its reason (the design session's review, 2026-12-09).
- *How:* `trading-bot-proof.timer` runs `live/proof/daily.py live_runs/$RUN_NAME` as the bot's user, at the lowest
  priority and the first the system stops if memory runs out (the bot never is). It works on a copy of those sessions
  taken first (one consistent moment) and writes `alerts_proof.json` in the run folder: the format of `alerts.json`
  plus the check's detail. The host reads every alerts file of the run, each while younger than its own
  `max_age_min` (the bot's: 90 min; the proof's: 25 hours); a proof that has not run for 25 hours is ignored, and
  `status` shows its date.
- *Only P1 is alerted:* P1 is exact (the same code on the same candles: any difference is a fault). P2 (positions)
  and P3 (return) depend on the market in `live` (fills, fees, funding): positions far from their targets already have
  their hourly alert (*broken*), the return is read in the report (L6).

**Case 6: no liquidation guard** (the operator's choice of option (a)).
- *Why:* the cap keeps the positions at most 3 times the account; at ×3 the 40 % safety stop acts after a move of
  about 13 % against all positions, Kraken liquidates at about 28 % (EU maintenance 5 %: 1/3 − 5 %). The only gap is a
  move above 28 % against all positions **within one hour** while at ×3; v8 holds ×0.34 on average, ×2.18 at its worst
  hour (where liquidation needs −41 %).
- Later, a topic: stop orders held at Kraken (they protect between hours and when the bot is down).

### The build (2026-12-08, branch `live-prep-hosting`; merging into master is the operator's go)
| Piece | Where | Proof |
|---|---|---|
| Stop and keep | `live/portfolio_paper.py` (the mark `keep_positions`, read at the stop, cleared at each start); `live/kraken.py` (`account` reads every position: a coin left out of the portfolio is seen and closed); `deploy/trading_bot/stop_keep.sh` (`sudo stop_keep`) | test: a live run stopped with the mark sends nothing; a new run with `size` 0.5 and without ETHUSD starts on the held positions: its first cycle's orders are target − held, ETHUSD closed, nothing else sent; a mark left by a stop during the warm-up is cleared at the next start; `stop_keep_proof.py`: 3 of 3 cases |
| Case 4 | `live/portfolio_paper.py` (`stop`: 3 retries, 30 s apart); `trading-bot.service` (`TimeoutStopSec=300`) | test: Kraken refuses once: the first retry closes everything, no alert; always: 3 retries, the positions said in `summary.md` and in `alerts.json` (broken) |
| Case 5 | `live/portfolio_paper.py` (each record written when it decides, after the hour's orders); `live/instance.py` (written whole, then renamed); `live/proof/portfolio_proof.py` (a running `paper` or `live` session: every bar but the last, without the balance columns) | test: during a run every record is written and the replay proof passes on it; the stop changes nothing before the last bar written |
| Alerts | `live/portfolio_paper.py` (`alerts.json`); `deploy/trading_bot/healthcheck.sh` (`HC_ALERTS`); `status` (two lines) | tests: every order refused: broken at the 2nd hour off target, not the 1st; the cap far below: high exposure at exactly the hours in `cap.csv`; `alerts_proof.py`: 9 of 9 cases; topic 70's fall proof gives its same result file |

- **Where it is off, nothing changes:** a fixed `paper` run (10 days) and a fixed `live` run (5 days, one refusal, one
  partial fill) on master's code and on this build: 33 files of 35 identical; `session.json` differs by the commit and
  `stopped_utc`; `alerts.json` is new; the replay proof prints the same and its `proof.json` only gains `running`
  (`06_live/fixed_run.py`, `compare.py`, `fixed_run_result.json`).
- **The bot's tests:** 1,832 passed, 16 skipped (the whole suite); the live, proof and report tests 85 of 85 on the final code.
- **Measured** (a real record's row, 49 columns, on the test machine): an hourly record after 3 months is 0.7 MB and
  0.14 s to write, after a year 2.9 MB and 0.47 s; ×72 hourly records on `v8_24coins`: about 10 s, then 34 s an hour,
  after the hour's orders (they are not delayed).
- **Known:** a session stopped before this build has no `stopped_utc`: the proof reads it as running and leaves its
  last bar out. Each record's balance columns show the balances when the file is written (a reference, in the
  engine's tracker): not a decision, left out of a running session's comparison.
- **Open point:** each hourly record is rewritten whole, so the writing grows with the run (about 10 s an hour after 3
  months, 34 s after a year, after the orders): acceptable now; if a run lasts long, append the new rows instead (the
  design session's review, 2026-12-08).
- **On the host, before live:** pull master once merged, then `install.sh` (the new unit, `stop_keep`); add the
  checks "fall 40 %", "broken" and "high exposure" (RUNBOOK 1.9).

### The build of the daily replay proof (2026-12-09)
| Piece | Where | Proof |
|---|---|---|
| The check | `trading-bot/live/proof/daily.py`; `portfolio_proof.p1_replay` names each row's session | test (86 of 86 live, proof and report tests): a running paper session, unchanged: identical, no reason, no file of the run changed; stopped, one forecast changed by hand in one record: that record *broken*; the next check (nothing changed): still *broken*; the record put back: identical, the session done; the next check proves nothing again; a session whose candles are missing: *broken*, "replay proof failed to run: FileNotFoundError ..." |
| The timer | `deploy/trading_bot/trading-bot-proof.service`, `.timer` (00:20 UTC; lowest priority; the first stopped if memory runs out); `install.sh` installs and starts it | on the host after the install: `systemctl list-timers trading-bot-proof.timer` shows the next run; one run by hand (`sudo systemctl start trading-bot-proof`) writes `alerts_proof.json` |
| The alert | `healthcheck.sh`: every `alerts*.json` of the run, each while younger than its own `max_age_min`; `status`: the line `Replay proof` | `06_live/alerts_proof.py`: 14 of 14 (the 9 earlier cases, and: the proof differs with the bot's alerts clean, 10 hours old still counted, 26 hours old ignored, identical, the proof's file alone) |

- **Where it is off, nothing changes:** the fixed `paper` and `live` runs again (`06_live/fixed_run.py`) against stage 6's:
  every file identical but `session.json`'s commit; the daily proof run on them adds only `alerts_proof.json`
  (6 of 6 identical each, 22 s).
- **Its cost:** on a 90-day paper session (2,160 hourly bars, 540 four-hour, 90 daily) 26 s for 6 records, against 22 s
  on 5 days: the warm-up replayed for each record dominates, the run's length adds little (4.3 s per record here).
  `v8_24coins` has 360 records with longer warm-ups: its replay proof measured 54 min on stage 5's 98 days (one core,
  0.92 GB): about an hour of the host's second core every night, at the lowest priority.
- **Known:** the host's current paper run (`paper_v8_20coins_sized`) has sessions stopped before stage 6's build (no
  `stopped_utc`): the check proves them every day. Harmless; the live run is a new run.

### Runbook rules (no code)
- The Kraken Futures account belongs to the bot alone: no manual position, no other trading on it.
- In `live`, a *bot down* email means: open Kraken's app and check the positions.
- After any stop that should leave the account flat, check in Kraken that no position is open.

## The decisions (one recommendation each; the operator decides)
| # | Decision | Recommendation | Status |
|---|---|---|---|
| L1 | The money | the account as it is (about 538 USD), at the final file's sizing; no extra reduction | **decided**: 538 USD from the start (the operator, 2026-12-08) |
| L2 | The trading key | a new key: trade yes, withdraw no, restricted to the host's IPv4; it replaces the read-only key in `kraken.env`; the read-only key deleted at Kraken | **decided** (2026-12-08) |
| L3 | The switch to `live` on the host | the same service; `run.env` gets `MODE=live` and one explicit line `ORDERS=--orders on` (absent: the bot cannot send); the unit passes `$ORDERS` as its own word (zero words when absent, systemd's rule) | **decided** and built (2026-12-09): `trading-bot.service`, `install.sh`'s template, RUNBOOK "The switch to live"; proof on the host: the running bot's command line (`ps`) ends with `--mode paper` |
| L4 | What must be true before the first order | all of: the host on master with the switch to live (L3); the final portfolio warmed up on the host in paper and one replay proof on it `identical`; the trading key installed (trade, no withdrawal, the host's address) and `live_check` reading the account (about 538 USD); the account flat (no position, no open order on Kraken Futures); the 6 alert checks green; the operator present for the first 3 hours (L5) | **decided** (2026-12-09): the first order **today** (the operator: "Not weekday morning but today") |
| L5 | The first hours | started by the operator at a chosen time, watched order by order: each order sent, accepted, filled at the intended size, any refusal; every position within half a step of its target | **decided** (2026-12-08) |
| L6 | The daily check | `status` every day (2 minutes, sent to Claude); the report (`run_report.py RUN --expected runs/stage5_mock/expected_range_28d.json`) every Monday, and every day the first week; the replay proof runs by itself every night (its line in `status`; a difference sends the broken email) | **decided** (2026-12-09) |
| L7 | Stop by hand | a *broken* email: `status` to Claude; the cause not clear within the hour: `systemctl stop` (a clean stop closes every position); "not flat after the stop": close those positions in Kraken's app; *bot down* over an hour: check Kraken's app, close the positions if the bot is not back; a fall email (20 %, 30 %): no action, a bad stretch, reviewed together, the safety stop (40 %) is the limit; a planned change: `stop_keep`; an emergency without the host: Kraken's app, close the positions and delete the API key | **decided** (2026-12-09) |
| L8 | Changing what trades | the design session prepares the new portfolio folder; then `stop_keep`, a new run name, a start. Smaller size, a strategy or coin off: nothing new trades, no test. A new strategy or coin on: only after its final test in the research. If the new run refuses to start (data missing): start the old run name again, it takes the held positions back | **decided** (2026-12-09) |
| L9 | The end of "closely watched" | at 4 weeks (about 6 January) the operation is judged (no broken, the replay identical, orders filled); the money only read against the 28-day range (`runs/stage5_mock/expected_range_28d.json`: from 2022 p10 −2.6 %, median 0.0 %, p90 +7.8 %, half the stretches lose, median worst fall 2.4 %; outside, below −2.6 % or a fall above 5.4 %: a look, not a verdict); the money review (carry on, change the size, stop) at about 3 months against the 98-day range | **decided** (2026-12-09; the design session's 28-day range) |

## Run log
| When (UTC) | What |
|---|---|
| 2026-12-09 14:05 | the replay proof on `paper_v8_24coins`: 96 of 96 records identical (hourly and 4-hour; 3 bars each, the last open) |
| 2026-12-09 15:38 | the trading key installed and read by `live_check`: account 538.60 USD; Kraken Futures: no open position, no open order |
| 2026-12-09 ~15:50 | **the live run started**: `live_v8_24coins`, `v8_24coins` on 538.60 USD; the bot's command line ends `--mode live --orders on` |
| 2026-12-09 15:50 to ~16:35 | the warm-up (24 coins, 360 instances): ended before 16:43; the liveness signal paused meanwhile (no summary.md before the warm-up ends) |
| 2026-12-09 17:00 | **the first live order**: ALGOUSD +3 (target 3.31, step 1), sent 26 s after the hour, filled 3.0 at 0.09676 (about 0.29 USD), Kraken's order id recorded. **Finding:** Kraken's reply to the order carries no fee: `fills.csv`'s fee is empty (the account's total includes it; the report's per-coin fees in `live` need it from Kraken's fills or account log) |
| 2026-12-09 17:42 | Kraken's app: the position ALGO Perp long 3.00 at 0.09676, the same order id; the trade's fee **0.0001451 USD on 0.2903 USD: 0.05 %, the taker fee assumed** (confirmed); `leveragePreferences: []` with the position open: cross margin on every coin ("10x" in the app is the coin's ceiling, not the leverage used) |
| 2026-12-09 18:00 | ALGOUSD +10 filled at 0.09425 (19:00 to 23:00: no order) |
| 2026-12-10 00:00 | **the daily strategies' first decisions: 11 orders sent, 11 filled whole, no refusal**, 22 to 28 s after the hour: ALGO +18, ATOM −7.1, BCH −0.01, DOGE −28, FIL −7.3, **GRT −79 (accepted on the EU account)**, INJ −0.8, LDO −16, NEAR −1, UNI −0.6, LINK −0.5; 32.59 USD traded (fees at 0.05 %: about 0.016 USD); held after: 33.81 USD, **0.063 × the account** (the strategies enter one by one from flat; v8 averages 0.34 ×); account 538.55; 8 cycles, 0 hours missing, no alert |
| 2026-12-10 00:20 | the nightly replay proof: **347 of 360 identical, 13 "differ": the broken email** (received). The 13: exactly the daily records holding a position (ALGO and ATOM two each, 9 coins one); the first difference on the column names' line, no decision line compared (one daily bar, the open last one set aside). **Cause: the check, not the bot.** The engine's end closes the position, and a closing lays a diagnostic column out differently (`debug_approve_allocation_change` as one column where the running record has it in sub-columns). Following L7, the cause clear within the hour: no stop |
| 2026-12-10 morning | **The fix, in the check only** (`portfolio_proof._on_our_columns`): on a running session, the columns both records have, by name, the decision columns (time, price, forecast, position, value) required in both, the balances never; a stopped session still byte for byte. Reproduced off the host (`06_live/replay_first_day_repro.py`: a paper run of the test portfolio from 2025-03-11, two daily records in position after their first day): **old check 4 of 6, new check 6 of 6**; the same run to 3 daily decisions (`replay_three_days_repro.py`): old 6 of 6, new 6 of 6, **one position changed by hand: 5 of 6, the changed record found**; live, proof and report tests 69 of 69 |
| 2026-12-10 11:37 | the fix on the host (master `4342b228232`, `git pull`, the bot not restarted); the replay proof by hand: **360 of 360 identical** (the daily records: their header and no row yet; the first compared daily row tonight) |
| 2026-12-18 12:00 | **Finding: Kraken's minimum order value, 0.01 USD.** SHIBUSD: position −475,000, target −476,754; the order −2,000 (one step is 1,000 SHIB at 0.0000032 USD: 0.0063 USD) refused every hour, 9 in a row: `ExchangeError: krakenfutures: createOrder failed due to tooManySmallOrders`. Kraken's error page (derivatives, updated 2026-12-10): "SMALL_ORDER_LIMIT_EXCEEDED: Notional size is lower than the small order threshold of 0.01 USD" (the REST name, as for `tooManyOrders`, is `tooManySmallOrders`). No risk (a gap of 0.006 USD); the bot has no such minimum: it sends the order again every hour. A proposal to the operator: an order worth less than 0.01 USD is not sent (as a difference under half a step) |
| 2026-12-18 | **The rule built** (the operator: "Build the 0.01 USD rule"): `kraken.MIN_ORDER_VALUE` = 0.01 USD; `portfolio.order` gives no order when the rounded difference × the coin's mark is below it (paper and live; `backtest` and `mock` unchanged: their simulated account has no minimum, an open point); at a stop, a position no order can close (worth under 0.01 USD) does not count as left open. Proof: SHIB's case (−2,000 at 0.000003153: no order; −5,000: sent); a live run on the fake Kraken with the minimum at 40 USD: no order under it sent, none refused, the stop's leftovers not "not flat"; the fixed paper and live runs (`06_live/fixed_run.py`) at 0.01 USD: 37 of 37 files identical; live, proof and report tests 90 of 90. On the host: a code change, so a restart (`stop_keep`, the pull, then the start: with the pending reboot) |
| 2026-12-18 | **The minimum in `mock` too** (the operator: "Merge and apply it in mock too", on the design session's recommendation; `backtest` unchanged): `portfolio_run.Start(min_order_value=)`, mock passes Kraken's. Proof: the stage 5 rehearsal rerun exactly (`v8_24coins`, 538 USD, the 98 days before 2026-12-08), old and new code **on the same candles** (`06_live/rehearsal_fixed_candles.py`): the 360 records byte-identical; orders filled 2,708 → 2,702; the old run had **7 orders under 0.01 USD, all SHIBUSD**, the new none; 60 coin-hours' orders changed (14 dropped, the rest following the slightly different position); final account 604.4200 → 604.4202 USD; fees 4.5938 both; files differing: only `coins.csv`, `account.csv`, `scales.csv`, `fall.json`, `highest.json` and `session.json` (commit, start time). P1 is unchanged (the records identical); P3 moves by 0.0002 USD over 98 days, far inside its tolerance. **Found on the way:** two fetches of the same past Kraken candles are not byte-identical: the volume comes back with float noise (`346.97` against `346.9699999999999`, 5 of 24 coins); a rehearsal is repeatable on its recorded candles, not on a new fetch |
| 2026-12-21 | **Master `15e3bdc3355` (the design session's E31) checked for the host before its update.** The host's exact files (`trading-bot/` without `local_data`, the recorder, `deploy/`) of `c1e526370a3` and of `15e3bdc3355` rebuilt; the stage 5 rehearsal on the same recorded candles on each: the old one reproduces the rehearsal (406 of 407 files identical, the 407th `session.json`'s commit); the new one: **orders, account and money byte-identical**; the 360 records identical **but for one added column**, `holding_target_allocation` (commit `dc6078566e4`, "record the target after the holding period"); the hourly paper and live path (`06_live/fixed_run.py` on both): the same, 12 records differ by that column only. No new file or setting on the host (requirements, units, settings unchanged); the pull downloads about 400 MB (2 GB unpacked, mostly research data not checked out). **The catch:** the nightly proof compares a stopped session byte for byte with today's engine; the session written by the old code lacks the new column: a false broken every night. **The update's procedure:** `stop_keep`; the replay proof by hand on the old code, so the stopped session is proven identical and `done`; then the pull and the reboot. A general rule for a later update that changes the records' columns: a topic for the design session |
| 2026-12-21 | **The host update's tests before the pull** (the operator's go, through the design session: "Go, you can give objective to live session (ensure necessary tests are done as well)"). **Test 2** (`02_backtest_mode.md`; `v8_24coins`, bars 1h, continuous, window w30 = 2025-09 to 2025-12, 538 USD; w31 and w32 refused: the local hourly files of 5 coins end 2025-12-31), old `4342b228232` and new `680da474d7f`: both P1 (engine) 360 of 360, P2 0.500, P3 PASS; the account identical (−7.0845 %); rule 6 before costs −7.4697 % → −7.4303 % (the flip's two legs counted); files: 45 identical, 336 records differ only by `holding_target_allocation`, `proof.json`, `session.json` (commit), `summary.md` (the run's name). **The mock rehearsal's proof on the new code** (recorded candles, 0.0001 0.005): first **FAIL on P2, 2.607 steps**: the mock's minimum order value (2026-12-18) leaves SHIB gaps no order can close, which P2 did not know; **the fix** (`9aec3e3dee0`, `034fa082f08`; reviewed by the design session): a gap above half a step passes only when the order closing it would be worth under the minimum at the hour's price (every mode but backtest; a gap with no recorded price is not excused); then **PASS**: P1 360 of 360, P2 0.500 (83 gaps held by the minimum, at most 0.0086 USD), P3 residual +0.0095 % over 97 days |
| 2026-12-21 12:42 to 17:00 | **The host update, done.** Before: 284 cycles, 0 hours missing, account 536.89 USD. `stop_keep` 12:42 UTC (positions kept). The replay by hand on the old code `4342b228232`: **360 of 360 identical**, `done: ["session_01"]` (2,732 s on the host). The pull to `38ba0ffe93b`; since `4342b228232`, `deploy` and requirements: `install.sh` only (requirements unchanged). Live tests on the host: **48 passed, 18 skipped, 1 failed**: `test_a_mark_left_by_a_stop_during_the_warm_up_is_not_carried_over` (written 2026-12-08) lacked the skip on the local price file the host does not hold, which the 18 others carry: fixed, `9dabc2b4ac9`; the restart on the operator's go (the design session agreeing). The reboot (security kernel) 13:59 UTC; the bot back by itself, `--mode live --orders on`, `session_02` launched 13:59:26. **The first cycle, 15:00 UTC: 24 orders, all filled whole, no refusal**: every position whose strategy holds none at the new session's start closed (a session's records start flat: the known behaviour of `stop_keep`), 152.78 USD traded, fees about 0.08 USD; SHIB −3,787,000 filled (11.74 USD, above the minimum); 16:00 ALGO +3, LTC +0.01; 17:00 ALGO +4. Positions on target (ALGO 15 for 15.36, LTC 0.04 for 0.042, the rest 0); account 536.11; 3 cycles, 0 missing, no alert. The daily strategies re-enter at 00:00 UTC; the new session's first nightly replay proof at 00:20 UTC |
| 2026-12-22 00:00 | **What the restart of 2026-12-21 cost (the design session's question). Finding: a restart loses the trades held by their holding period, `stop_keep` or not.** *The rule (code):* a new session's records start flat and its warm-up bars never reach the holding period (`core/trading_bot.py:401`; its state starts empty at the first decided bar, `:506`). At that bar a record takes what its forecast says then; a trade whose forecast is back to 0, kept only by `min_holding_bars`, is not taken back (`core/holding_period.py:59`), nor is a target under the trade gate. *Measured off the host* (`06_live/restart_repro.py`, `restart_result.json`: both sessions rebuilt with the bot's own `PaperRun` on Kraken's candles; it agrees with the host's first order, the 152.78 USD closed at 15:00 (153.27) and the ALGO and LTC targets of 17:00): of the **98 records held at 12:00 (195.04 USD)**, at 00:00 UTC **25 are back** (54.51 USD; 55.53 without the stop), **63 are lost (134.08 USD)**, 10 had ended anyway. Lost: 011-01 94.18 USD (43 records entered on 12-21 00:00 for 2 or 3 days, closed after 15 hours), 092-01 34.17, 032-01 5.52, 001-01 0.22. The book: **60.84 USD instead of 195.94** (net by coin 55.25 instead of 172.24). *Back to the book without the stop:* the lost trades would have ended by themselves: 092-01 by 12-22 20:00, 011-01 on 12-23 and 12-24 00:00, 032-01 by 12-28 00:00 UTC; small differences from the trade gate can last longer. *Money:* 536.89 (12:42) → 536.11 (17:00): about −0.78 price moves until 15:00 (interpolated from hourly prices), −0.08 fees, −0.03 after; 0.11 unexplained. From 15:00 to 00:00 the book without the stop made −0.33 USD, the session's −0.06: this time the lost trades were losing ones; that is chance, not a gain of the rule. **The nightly proof cannot show this:** it replays the session from its own flat start. The texts above on `stop_keep` ("never worse in fees", "it takes the held positions back", L8) hold only for the trades whose forecast is still on. **Confirmed on the host (2026-12-23, its orders pasted by the operator):** the positions its orders add up to after 00:00 are the rebuild's on the 24 coins, but for the rounding to Kraken's steps |
| 2026-12-23 09:00 | **Every order of the live run so far, exported for the design session's cost check** (`06_live/live_fills.csv`, read on the host by the operator, read only): 356 orders from 2026-12-09 17:00 to 2026-12-23 00:00 UTC, 1,119.56 USD traded; 336 filled whole, none partly, 20 refused (SHIBUSD −2,000, hourly on 12-18 from 04:00 to 23:00, under Kraken's minimum; none since). Hours missing: 0 (284 cycles in `session_01`, 43 in `session_02` to 09:00). `close`: the price the bot decided on (`coins.csv`, `mark`); `sent_utc`: written after Kraken's reply. The fee is not in the file: 0.05 % read on the first fill (above), taken for the others |
| 2026-12-10 17:00 | 25 cycles, 0 hours missing, no alert, no error; positions unchanged since 00:00 (on target); account 539.02 (538.60 at the start: +0.42 USD) |

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-08 | L1: 538 USD from the start | the operator | "538 from the start" |
| 2026-12-08 | The six cases above, their needs, all before live; the alerts in four categories; the cap stays (shrinks and keeps trading), a stop only when liquidation is close | the operator | "Agree on needs 1, 2, 3, 5, all before live"; on the cap: "Hard stop is loosing money due to fees. So no"; on liquidation: "having a hard stop from a liquidation risk close" |
| 2026-12-09 | Live today on a partial replay proof on the host: the hourly and 4-hour records (96) before the first order; the 11 daily strategies' records (264) first proven by the nightly check at 00:20 UTC (they decide at 00:00); stage 5 proved all 360 on the same code and Kraken's candles. The final portfolio's warm-up on the host: about 46 min (with the old run's replay proof on the other core); the alert's liveness paused during it (a new run has no summary.md until its warm-up ends) | the operator | "yes all green, go live today" |
| 2026-12-09 | L4 (the first order today), L6, L7, L8, L9 (operation judged at 4 weeks, money at about 3 months); GRT kept, its first order watched (Kraken's list: tradeable on the EU platforms, no EU margin entry); the trading key created on the live day | the operator | "L4 6. Not weekday morning but today. Rest is ok" |
| 2026-12-09 | L3 built; the host runs the final portfolio in paper until the live day (its warm-up and the nightly check on it); GRT asked to the design session; the trading key created now, installed on the live day | the operator | "Go for 1 to 4" |
| 2026-12-09 | The daily replay proof, automatic, a P1 difference sends the broken email; the stage 6 build merged into master | the operator, in the design session | "Go for both" |
| 2026-12-08 | The answers to the cases: stop and keep (one command, for a planned change only; a normal stop, a reboot, a crash and the safety stop close as today); case 4: 3 retries 30 s apart, stop limit 300 s; case 5: records written as they decide; the alerts *broken* and *high exposure*, the 0.40 level for the safety stop; no liquidation guard (stop orders at Kraken: a topic, later); L2 and L5 | the operator, in the design session | "Agree, go for all"; on resume: "what would be the difference with a simple stop bot and keep positions followed by standard bot change, followed by a start" (no replay) |
| 2026-12-08 | Stage 5 is the rehearsal; no mock on the host and no paper day on `v8_24coins` before live | the operator, in the design session | "Go for all": what a paper day would check is covered (the 24 coins' candles and decisions by the rehearsal, the host by stage 4's 300 of 300); the unknown left is the orders, which only live tests |
