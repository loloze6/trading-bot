# Stage 3: the mechanisms that let the bot be set

Status: **mechanisms agreed with the operator, specified one at a time** (started 2026-12-03); **built, and merged into
master 2026-12-04** (Decisions). Branch `live-prep-bot-parameters`. Nothing in `trading-bot/` changes before the operator's go on each card (CLAUDE.md,
"Shared code needs the operator's go").

**Scope (the operator, 2026-12-03): this stage builds mechanisms, not values.** As in stage 2, which coins, how much
money, how large a fall are chosen later and written in the launch file; this stage makes the bot able to take them.

## Business objective, one question
**What must the bot be able to do so that the operator can set how much it trades and when it must stop, and then
let it send real orders?**

## What already exists (stage 2, measured)
| Need | Mechanism | Where |
|---|---|---|
| Trade a list of coins and strategies at fixed weights | `portfolio.json` | `02_portfolio_config.md` |
| Know the money it has | the account's value read from Kraken (`paper`, `live`) or simulated (`backtest`, `mock`) | `02_target_per_coin.md` |
| Round orders to Kraken's smallest quantity | the coin's step, read from Kraken at start | `02_execution.md` |
| Refuse a strategy that is not warmed up | refuse to start, listing every pair | `02_warm_up.md` |
| Stop by hand | a stop closes every position | `02_stop_restart.md` |

## What is missing: three mechanisms, built in this order
| # | Mechanism | In plain words | Card | Status |
|---|---|---|---|---|
| 1 | **Size** | one number that multiplies every position: 1 as in the research, 0.5 half, 2 double | `03_size.md` | built 2026-12-04 |
| 1b | **Coin scaling** | each coin's money at a set daily volatility, then one correlation factor; a switch back to the size alone | `03_coin_scaling.md` | built 2026-12-07 |
| 2 | **Safety stop** | if the account falls X % below its highest value, the bot closes everything and stops; only the operator restarts it | `03_safety_stop.md` | built 2026-12-04 |
| 2b | **Cap on leverage** (topic 70) | `max_leverage` in `portfolio.json`: the open positions' total value kept at most that many times the account, every coin scaled alike (`cap.csv` when it acts); absent: no cap | topic 70 (`strategy_designer_v2/steps_cards/topics/70_structuring-leverage.md`) | built 2026-12-07 |
| 3 | **`live` mode** | the bot sends its orders to Kraken: the trading key, an order refused or partly filled, a switch at launch against sending by mistake | `03_live_mode.md` | built 2026-12-04; trading real money since 2026-12-09 (`06_live.md`) |

## After these three: what can be launched
| Mode | Can run today | After the three mechanisms | Still needed before it runs for real |
|---|---|---|---|
| `backtest` | yes | yes, with size and stop | nothing |
| `mock` | yes (Kraken's public candles, no key) | yes | nothing; stage 5's comparison month is its own work (`05_mock_paper_trading.md`) |
| `paper` | yes, built and tested offline; real runs on the host from 2026-12-06 (`04_hosting.md`) | yes | nothing (stage 4 done 2026-12-08) |
| `live` | yes (built 2026-12-04) | yes | nothing: the trading key, the host, the values and stages 4 and 5 were in place before live, 2026-12-09 (`06_live.md`) |

## Operational cases
What the bot does in each case while it runs (a stop, a crash, a control, a change of setting or of portfolio):
`03_operations.md` (agreed and built 2026-12-04; case 12 came with `live` mode, case 3's restart and alert with hosting, stage 4).

## Clean-up (proposed 2026-12-03; done 2026-12-04 on the operator's go "Go for all")
The audit of stage 2's work against the card standard. Fixed already (documentation only): stale statuses in
`02_bot_portfolio.md` ("nothing is built", `paper` in a simulated account, B.9 "in progress"), `00_plan.md`'s stage 2
and 3 lines, `02_modes.md` (where `live` is built), the missing decisions section of `02_slice.md`.
Done (both rows); `live_check` kept (moved to `live/kraken.py`, the read-only connectivity check, useful for the host); `build_book` moved from `runner.py` to `live/instance.py`, unchanged; the sizing test checks `instance.py`. Proof: below, "Clean-up proof" (no folder `cleanup_proof/` is in the repository).
| # | What | Why | Risk |
|---|---|---|---|
| 1 | **Remove the one-strategy live path** (the live branch's, 2026-11-18): commands `run_live` and `live_check` in `main.py`, `live/runner.py`, `live/proof/replay_session.py`, `tests/test_live_session_parity.py` (and the sizing test's check of `runner.py`, moved to `portfolio.py`), the three old run folders `live_runs/first_paper`, `high_rsi_trend_paper`, `uptrend_momentum_paper` | two live paths for one job: `run_portfolio` runs one strategy on one coin as well (a `portfolio.json` with one of each), with the same warm-up, records and proof; git keeps the old one | the bot's tests change (the old path's go away); the proof: the remaining suites pass, and the portfolio's Tests 1 and 2 are unchanged |
| 2 | **Replace `live/card.md`** (the one-strategy card) by the bot's function card: what the portfolio bot is, its four modes, its commands, and a map from each file in `live/` to the card that specifies it (`live_preparation/02_*`, `03_*`); `live/validation/reading.md` (the old path's measured facts, e.g. Kraken publishes an hour's candle within 2 s) kept as history and referenced | one entry point for whoever opens `trading-bot/live/` | none (documentation) |

### Clean-up proof (2026-12-04)
The safety stop's proof run without `stop_fall` (v8, 12 coins, window w30, 180 instances), rerun after the clean-up
(`build_book` moved, `runner.py` removed) against the same run before it: **199 of 201 files identical**; differ only
`session.json` (start time, commit) and `summary.md` (the run's name). The suites: below, "Suites after stage 3".

### Suites after stage 3 (2026-12-04, before the merge into master)
Bot: **1,735 passed, 16 skipped, 0 failed** (+3 `live` tests; the old path's parity test removed; the 16 skips are
this container's: local data files and old commits it lacks, none in `live/`). The cards' suite: **338 passed**.

## Values, for later (measured 2026-12-03, not decided)
Kept so they are not measured again; the operator chooses them when the mechanisms are built. The measurement
scripts: `parameters/`.
- Coins: 40 of the 375 (strategy, coin) pairs of v8 on its 25 coins are in no test result (the hourly and four-hour
  strategies were never run on ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE: no hourly research data; 077-01 and
  067-02 never on ONDO, TAO). The 21 coins where all 15 strategies were tested: AAVE, ADA, AVAX, BTC, DOGE, ETH, INJ,
  LTC, NEAR, SUI, TRX, XMR, XRP, ZEC and the 7 final coins. TAO warms up for every strategy from about 2027-02-15.
- Money in use at size 1: on average 7 % of the account, at most 70 % (no borrowing needed).
- Rounding to Kraken's steps (21 coins): at 5,000 USD × size, 1.7 % of the targets misplaced; at 2,000, 4.2 %; at
  10,000, 0.8 %.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | This stage builds mechanisms, not values | the operator | "This session should not focus on parametization of the bot, but on building the mechanism" |
| 2026-12-03 | Three mechanisms, in this order: size, safety stop, `live` mode | the operator | "Yes go" |
| 2026-12-04 | The size built | the operator | "Yes go, build the size" |
| 2026-12-04 | The operational cases agreed; the safety stop, `SIGTERM` and the lock built | the operator | "Please implement the changes then" |
| 2026-12-04 | `live` mode built; the clean-up done; stages 2 and 3 merged into master | the operator | "Go for all" |
