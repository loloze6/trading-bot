# Stage 2: the bot runs a portfolio

Status: **specification, for the operator's reading** (2026-12-03). Nothing is built; nothing in `trading-bot/` changes
before the operator's go on this card (CLAUDE.md, "Shared code needs the operator's go").
Where: `live_preparation/` (`00_plan.md`, stage 2). Branch `live-prep-bot-portfolio`.
Shape: a function card (`strategy_designer_v2/steps_cards/HOW_WE_DESIGN_A_CARD.md`), adapted: no AI section (no model
call); "the current state" and "the gap" are added because this card specifies a change to existing code.

## 1. Business objective, one question
**Can the bot hold, in one Kraken Futures account, on every coin and at every bar, the position the research's
portfolio holds (v8: 15 strategies at fixed weights on 25 coins), each strategy deciding exactly as its backtest
decides?**

Why it matters: the research judged v8 on returns made by `combine.py` after the fact, strategy by strategy and coin
by coin. A live bot that decides differently, or sizes differently, trades another portfolio than the one that passed
its final test. Stage 5 (the mock) checks this card's answer on a real month.

### The words (each consistent with the research's own definitions)
| Word | Meaning | Research source |
|---|---|---|
| **Portfolio (a version)** | a fixed list of strategies, each with a fixed weight; v8 is `orchestration/combine/portfolios/v8/portfolio.json` (`books`: key, weight, boxes) | `combine/card.md`, rules 1 to 6 |
| **Strategy** | one research book: one strategy config (its plan's `<id>_config.json`, found by `common_record.find_plan`) and one bar size (1d, 4h or 1h, the key's suffix). The same config runs on every coin it trades | `common_record/card.md`; `combine/helper/combine.py` |
| **Coin-strategy pair (a pair)** | one strategy on one coin: the unit the backtest runs (`launcher.run_backtest` is single-coin). **v8 has 335 pairs**: each strategy on the coins of its common record (`orchestration/common_record/<run>/<id>.json`, `coin_windows`): 25 coins for 10 daily strategies, 23 for 2 daily ones, 16 for the 3 hourly and the 4-hour one (the coins with hourly data in `trading-bot/local_data/`) | `common/data_use.md`, step 9 |
| **A pair's book** | the backtest's own simulated account for one pair (`MockPortfolioInfo` + `MockExecutionHandler`, Kraken futures costs), starting at 1,000: what the research's chart files record as `position` and `value` | `common/lib.py`, `coin_days`; `trading-bot/core/launcher.py`, `run_backtest` |
| **A pair's allocation** `a` | the book's position value over the book's value after the bar's decision (`postRebalance_current_allocation`), signed, between -2 and +2 (every v8 config sizes by `vol_target` with `max_allocation` 2) | `execution/forecast_manager.py` |
| **A strategy's weight** `w` | rule 5: 1 ÷ the number of strategies in its most crowded box, fixed once (v8: 0.333, 0.2, 0.2, 0.125, 0.111 and ten at 0.1; sum 1.97) | `combine/card.md`, rule 5 |
| **The coin's share of the account** | 1/N of the account's value, N the portfolio's coins (25): rule 6 takes "the mean over the coins of that day", each coin counting once | `combine/card.md`, rule 6; `combine.py`, `portfolio` |
| **The net target on a coin** | (account value ÷ N) × Σ over the coin's pairs of w × a, in USD, signed; ÷ the price: in coins. The same "net position" `01_funding_check.md` defines (there with a ±1 position) | `01_funding_check.md`, "Definition" |
| **The position on a coin** | the signed quantity of the coin's Kraken linear perpetual `PF_<COIN>USD` held (1 contract = 1 coin; BTC is `XBT`) | `live/card.md` on branch `live-kraken-futures` |
| **A bar of each size** | 1h, 4h, 1d candles in UTC; a bar of size s starting at t is complete once t + s has passed; 4h bars start at 00, 04, ... 20 UTC; daily bars at 00:00 UTC. Live builds every size from completed hourly futures candles | `core/launcher.py`, `parse_interval_seconds`; the live branch's measure (hourly to daily: 913 of 913 days identical) |
| **Decision** | what a pair does at a bar's close: the strategy's forecast, its sizing, the 0.2 band, the holding period, then its book's new allocation (`TradingBot._process_symbol_candle_completion`, unchanged) | `core/trading_bot.py` |
| **Warm-up** | 2 × `required_bars` bars before the first traded bar, fed through the same decision code without trading (`warmup_prefetch`); readiness checked on a copy of the strategy at the first traded bar | `core/launcher.py`, `run_backtest`; `core/trading_bot.py`, `warmup_cutoff_timestamp` |
| **State between bars** | everything a pair carries from one bar to the next: the strategy's buffer and regime counters, its book (cash, position), the remembered signal of the sizing band (`_held_signal_allocation`), the holding period (`core/holding_period.py`), the gap tiers. And for the portfolio: the account's positions and value | `core/trading_bot.py`, `__init__` |
| **Rebalance of a coin** | setting the coin's position to its net target: one order per coin, the difference rounded to the instrument's step | new (this card) |

**Why this can't leak** (holds for every part below): a pair decides on completed candles only (the one Kraken is
forming is dropped, `live/kraken.py` on the live branch); a bar is decided once its whole period has passed; the
portfolio layer reads only the pairs' allocations already decided and the account's value at that moment.

## 2. The current state, measured (2026-12-03)
Two code bases exist. **(a) This branch** (`trading-bot/`, the research's engine). **(b) Branch `live-kraken-futures`**
(the operator's live mode, last commit 2026-11-18, **not merged** into master nor into this branch).

### 2.1 How the research runs a strategy (the reference)
`04_backtest/helper/run_backtest.py` → `trading-bot/backtest/run_protocol.py` → `core/launcher.py`, `run_backtest`
(one coin, one window) → `core/backtester.py`, `BacktestEngine` → `core/trading_bot.py`, `TradingBot`, one call of
`_process_symbol_candle_completion` per bar.
| Aspect | What the backtest does (file, function) |
|---|---|
| Processes | one engine per coin and window; one strategy, one coin (`run_backtest`: "Wire and run a single-symbol backtest") |
| Config | `AdvancedStrategy(config_path)` (`strategies/main_strategy.py`); the band from `config.json` `risk_management.controls.min_allocation_change` 0.2 unless the config overrides it; `strategies.sizing` to `ForecastManager`; `strategies.min_holding_bars` to `HoldingPeriod` |
| Venue and costs | `VENUE = ("kraken", "perp")` (`run_backtest.py`) → `backtest/venue_resolver.py`: Kraken **spot** prices as a labelled proxy, Kraken **futures** fee (5 bps) and per-coin slippage (`config/cost_model.json`), funding not modelled |
| Bars | the plan's `data-bar` (1d, 4h, 1h); the engine reads `local_data/kraken_<COIN>_<bar>.csv` |
| Windows | 32 windows of 4 months (`04_backtest/windows/research_2016.json`); each window is a separate run: a fresh strategy, a book at 1,000, flat at the start, **closed at the window's end** (`BacktestEngine._end_of_backtest` → `TradingBot.stop`) |
| Warm-up | 2 × `required_bars` before each window (`run_backtest`, `warmup_prefetch=True`), checked against the holdout |
| Gaps | gap detection and the default gap policy on (`run_backtest` defaults) |
| Risk | the 0.2 band; the portfolio risk gate off (`config.json` has no `portfolio_controls`) |
| Portfolio | **none in the engine**: `combine.py` builds it after the fact: each pair's daily return from its book's value, × w, summed per coin, mean over the coins of the day (`per_coin`, `portfolio`) |

### 2.2 The live path on this branch (a)
| Aspect | Measured |
|---|---|
| Start | `python main.py run_bot` → `Launcher.run_bot` (`core/launcher.py:308`) |
| Strategies per process | 1: `AdvancedStrategy()` reads the one file `trading-bot/strategy_config.json` (`launcher.py:319`) |
| Coins per process | 1: `TradingBot.__init__` refuses more than one symbol (`trading_bot.py:97`: "a capable multi-symbol path is a separate orchestrator, not this class behind a flag") |
| Exchange | **Binance margin** (`execution/execution_handler.py`, `ExecutionHandler`: `create_margin_order`, margin loans); prices from Binance tickers polled, candles built from ticks (`data/data_manager.py`, `_rest_price_fetcher`) |
| Warm-up | **none** (`launcher.py:372`: "TODO: load historical warmup data before going live") |
| Records | none usable: `run_bot` passes no `portfolio_state_tracker` nor `performance_tracker` to `TradingBot`; with them `None`, the per-bar record (`trading_bot.py:678`) and the stop (`trading_bot.py:744`) fail; `run_bot` has no test (its own comment, CUL-25) |
| Verdict | **not usable for v8**: wrong venue, no warm-up, no records, one pair |

### 2.3 The live mode on branch `live-kraken-futures` (b)
`trading-bot/live/` (`card.md`, `runner.py`, `kraken.py`, `proof/`), `python main.py run_live --run NAME --strategy
PATH --symbol BTCUSD`.
| Aspect | Measured (its card and validation reading, `live/validation/reading.md`) |
|---|---|
| Unit | **one pair per process**: one strategy config (copied into the run folder), one coin |
| Data | Kraken Futures `PF_` completed hourly candles, polled every 60 s, combined into the bar (`DataManager.ingest_completed_rows`) |
| Decision | `TradingBot._process_symbol_candle_completion`, unchanged; the book is the backtest's (`build_book`: same classes, Kraken futures costs, the band, the gap policy) |
| Warm-up | 2 × `required_bars`, fetched at the start; readiness on a throwaway copy |
| Orders | **off** (steps 4 "orders logged" and 5 "real orders" not started) |
| State | in memory; **a restart warms up again and restarts the book flat from the account's value**; **stop closes the book's position** (operator 2026-11-17: "close for security") |
| Records | `live_runs/<name>/`: `candles.csv` (every candle fed), `local_book.csv` (the backtest's per-bar record), `real_book.csv`, `summary.md`, `run.log` |
| Proof | replay: the backtest engine on the session's recorded candles gives a **byte-identical** `local_book.csv` (60 simulated days; `tests/test_live_session_parity.py`); backtest unchanged (24 of 24 files, `live/proof/backtest_fingerprint.py`) |
| Real run | `first_paper` decided 1 bar (identical on replay), then the three runs stopped on 2026-11-18 about 19:00 UTC |
| Spot vs futures | on 321 days, 5 decisions differ between spot and futures candles, all from the 0.2 band crossed on one side only; topic 09 |
| Shared code it changes | `core/launcher.py`, `core/trading_bot.py`, `data/data_manager.py`, `execution/execution_handler.py`, `execution/portfolio_info.py`, `main.py`, `config/settings.py`, `requirements.txt` (Binance live code removed; `ingest_completed_rows`; `build_risk_and_forecast_managers` made a function) |
| Merge onto this branch | measured with `git merge-tree` (base = the master it last merged, `5a24022249a`): **one text conflict, `.gitignore`**; the five shared bot files merge without conflict. **It does not run as merged**: `live/runner.py` imports `DEFAULT_GAP_POLICY`, which master replaced since by `default_gap_policy(interval_seconds)` (one day of bars of the bar size, `core/launcher.py:622`). With that one line adapted (on a scratch copy, not committed), the live tests pass: 6 of 6. The full suites: 2.5 |

### 2.4 v8's strategies in the bot, measured
| Check | Result |
|---|---|
| Each v8 config found (`find_plan`) and loaded by `AdvancedStrategy(config_path)` on the pinned venv | **15 of 15 load unchanged**; none needs an aux feed (`required_feeds` empty) |
| Bar sizes | 11 daily, 3 hourly, 1 four-hour |
| Sizing, band, holding | all `vol_target` (window 60, `max_allocation` 2); none overrides the 0.2 band; `min_holding_bars` 1 to 72 bars (one has none) |
| Warm-up (2 × `required_bars`) | daily: 122 to 962 days; 4h: 722 bars (120 days); 1h: 2,882 bars (120 days) for two, **18,960 bars (790 days)** for one |
| Kraken Futures history for it (`PF_` opening dates, public API) | covers **334 of 335 pairs** today; the one short: `011-01 ... turbulent-weekend-fall-rebound_1d` on TAO (needs 962 days, TAO's perpetual has 889; covered about mid-February 2027) |
| Instrument steps (smallest order), at today's prices | from 0.003 USD (PEPE) to 7.16 USD (ZEC); BTC 5.52, XMR 3.43, NEAR 3.12, BCH 2.00, TAO 1.70, ETH 1.56; 15 coins under 1 USD |
| v8's measured crowding | the weighted positions add up to more than one full position on 0.06 % of coin-days (`measures.json`, `overlap_share`); a coin's mean net position when traded: 0.105 of its share (`01_funding_check.md`) |

### 2.5 Tests today
- This branch's bot suite and the merged tree's suite: run on the pinned venv on 2026-12-03, result in the box below
  (filled when the run ends).
- `run_bot`: no test. The live branch: `tests/test_live_kraken.py` (5), `tests/test_live_session_parity.py` (parity).

| Suite (pinned venv, 2026-12-03) | Passed | Skipped | Failed |
|---|---|---|---|
| This branch, `cd trading-bot && pytest -q` | 1,702 | 8 | 0 |
| The merged tree (scratch copy, gap-policy line adapted) | 1,700 | 16 | 0 |

The merged count is not yet a proof: it ran on a scratch copy outside git (the extra 8 skips are not explained yet,
likely tests that need the repository or files the copy lacks). B1 reruns it on the real merge and explains every
difference before anything is committed.

### 2.6 What the research's wrapper does that live does not, and the reverse
| The backtest does, live does not | Effect on comparing them |
|---|---|
| Restarts every pair flat at each 4-month window, closes it at the window's end | live is continuous: around a window's start the backtest can be flat where live holds. The stage 5 comparison is made against the backtest run as **one window** over the mocked span, with the same warm-up start (what the live branch's replay already does), not against the research's windows |
| Reads Kraken **spot** candles | live reads futures candles: small decision differences (5 in 321 days on 2 strategies), topic 09, accepted |
| Each pair's book compounds on its own; the portfolio is a weighted mean of returns | live has one account; the net target recomputes the shares from the account's value (4.2, step 3: the daily re-base) |
| Fills every order at the close with a modelled slippage, any size | live fills at the market, in whole steps |

| Live does, the backtest does not | Effect |
|---|---|
| Nets the pairs of one coin into one position | fewer orders and costs than the sum of the books' (the backtest is conservative here) |
| Pays (or receives) funding | about 1.2 points a year on v8 (`01_funding_check.md`); recorded, not decided on |
| Rounds every order to the instrument's step | a gap between the target and the position of at most half a step per coin; its size depends on the account (stage 3) |

## 3. The gap, item by item, against what v8 needs
| # | v8 needs | Exists | Missing |
|---|---|---|---|
| G1 | 335 pairs running at once | one pair per process (live branch) | many pairs in one process |
| G2 | the weights and the coin's share: a net target per coin | only after the fact, in `combine.py` | the net target, live |
| G3 | one position per coin on one account | the book per pair | netting the pairs of a coin into one order |
| G4 | 1d, 4h and 1h bars side by side | one bar size per process, from hourly candles | one hourly feed per coin, shared by its pairs of every size |
| G5 | warm-up per pair (up to 962 days; 18,960 hourly bars) | per pair, from futures candles | fetching each coin's history once for all its pairs; the pair whose history is short (TAO) |
| G6 | orders on Kraken Futures | none (orders off) | the order path, and a mock exchange for stage 5 |
| G7 | state kept across a stop and a restart | restart flat; stop closes | a restart that resumes every pair where it was, positions untouched |
| G8 | costs | the books priced as the backtest | the real fills and fees recorded beside the books' |
| G9 | funding | nothing live | funding paid recorded per coin and day |
| G10 | records for stages 5 and 6 | per pair (`local_book.csv`) | per coin and hour: the pairs' allocations, the target, the position, the order, the fill |
| G11 | minimum order sizes | none | rounding to the step, and the gap it leaves, recorded |
| G12 | risk limits at the account level | the 0.2 band per pair; the risk gate (off) works per pair | none decided: stage 3 (the bot's parameters). This card adds no limit (CLAUDE.md: no gates the operator did not ask for) |
| G13 | the code on one branch with the research's current engine | live branch unmerged | the merge, with its proof |

## 4. Options and recommendations

### 4.1 The overall design
| Option | Gain | Effort | Risk |
|---|---|---|---|
| A. **One process per pair** (335 copies of the live mode, orders on) | no new code for the decision | small code, heavy operation: 335 processes, 335 warm-ups, each coin's candles fetched by up to 15 processes | **wrong**: one account holds one position per coin; 15 processes writing the same position overwrite each other; netting still needs a coordinator. Rejected |
| B. One process per coin (25), its pairs inside | fewer processes | medium | the account's value and the coin's share are shared across processes: a coordinator again. Rejected |
| C. Make `TradingBot` multi-coin, multi-strategy | one engine | large: the backtest's own decision code changes | the research's results stop being reproducible by the same code; `TradingBot`'s own comment rules it out. Rejected |
| **D. One process: a portfolio layer above unchanged pairs** | every pair is the backtest's own decision unit, unchanged; one feed per coin; one order per coin; one place for the account | medium, all new code in `trading-bot/live/`; the shared code touched only by the live branch's merge | low: the decision code is the backtest's; parity is checked by replay, as the live branch already does |

**Recommended: D.** It is the "separate orchestrator" `TradingBot`'s comment names, and the shape `combine.py` already
has: pairs decide alone; the portfolio only weighs and adds.

### 4.2 How D works, bar by bar
1. **Start.** Read the run's `pairs.json` (below). For each pair, build its book exactly as the live branch's
   `runner.build_book` does (the backtest's classes and costs), book at 1,000.
2. **Feed.** Each hour, a few seconds after the hour, for each of the 25 coins: fetch the completed hourly futures
   candles since the last one fed (one request per coin), append them to the coin's candle record, then hand the
   same rows to every pair of that coin (`DataManager.ingest_completed_rows`); each pair's own `CandleBuilder` closes
   its 1h, 4h or 1d bar and decides inside (unchanged).
3. **Target.** After every coin has been fed for that hour, for each coin c whose pairs decided a change of position
   this hour, and **for every coin at 00:00 UTC** (the daily re-base: rule 6 weighs the pairs' returns day by day):
   `target_c = (V / N) × Σ_pairs of c  w × a / price_c`, V the account's value read then, `a` each pair's
   allocation after its last decided bar, `price_c` the last hourly close.
   Between those times the position drifts with the price, as each book's position does in the backtest.
4. **Order.** `diff = target_c − position_c`, rounded to the instrument's step; an order when the rounded `diff` is at
   least one step (a market order). Mode `off`: nothing computed past the target;
   `log`: orders written, not sent; `on`: sent (to the mock or to Kraken, per `target`).
5. **Record** (below), then wait for the next hour.

Why the pairs' decisions equal the backtest's: a pair reads only its coin's candles and its own book; nothing of the
real account reaches it. So the replay proof of the live branch (byte-identical records) applies to each pair.
Why the account follows the research's portfolio: step 3 is rule 6 written as a position instead of a return; the
remaining differences are the ones listed in 2.6 (steps, netting, fills, funding, futures prices), each recorded.

### 4.3 Each gap: options, one recommendation
| # | Options | Recommended, and why |
|---|---|---|
| G1 | A, B, C, D (4.1) | D |
| G2 | (i) the target from the pairs' allocations and the account's value (4.2, step 3); (ii) each pair a sub-account with its own money | (i): one account, rule 6's own arithmetic; Kraken sub-accounts for 335 pairs do not exist in practice |
| G3 | (i) one order per coin for the net difference; (ii) one order per pair change | (i): one position per coin exists anyway; (ii) pays costs twice when two pairs move in opposite directions |
| G4 | (i) one hourly feed per coin, each pair builds its size; (ii) fetch each bar size separately | (i): one request per coin and hour; hourly to daily measured exact on Kraken Futures (913 of 913 days) |
| G5 | (i) warm-up per pair from one fetch per coin (the longest need of its pairs); (ii) per pair | (i). A pair whose futures history is shorter than its warm-up **does not trade until it is** (the research's own rule: a coin is left out of a window whose warm-up its history does not cover, `data_use.md` section 3); today: 1 pair, TAO, until about mid-February 2027; counted in the summary |
| G6 | (i) one exchange interface with two implementations, Kraken and a mock (candles from files on a simulated clock, fills at the close with the backtest's cost model); (ii) Kraken only, tested with a fake | (i): the mock is stage 5's instrument and the tests' fixture; same interface, so the code that trades is the code that is mocked |
| G7 | (i) **replay**: every candle fed is recorded; a restart rebuilds every pair by feeding the recorded candles again from the run's warm-up start (orders off during the replay), then reads the real positions and resumes; (ii) save each pair's internal state to disk (buffers, regime counters, holding...); (iii) warm up again and start flat (today's live mode) | (i): no change to any strategy class (they have no save/load today), the state is exactly the uninterrupted one because the code is deterministic, and the replay is the parity proof itself. Cost: the replay grows with the run (a year of hourly bars for 48 hourly pairs: minutes, to measure in B5). (iii) changes the decisions after each restart: rejected |
| G8 | record the real fill price and fee per order beside the books' modelled costs | as stated; no model change |
| G9 | record the funding paid per coin and hour from the account (Kraken Futures account log) | record only; the decision never reads it (`01_funding_check.md`) |
| G10 | the files of 4.5 | as stated |
| G11 | (i) the exchange's step only; (ii) a larger minimum ("dust" threshold) | (i): the simplest rule, no number to choose; the gap it leaves is recorded per coin; the account size that keeps it small is stage 3's (see Q5) |
| G12 | none in this card | stage 3 |
| G13 | (i) merge `live-kraken-futures` here, then build on `trading-bot/live/`; (ii) start again from this branch | (i): it is the operator's work, proven (parity, backtest unchanged); it merges with one text conflict (`.gitignore`) and one line to adapt (the gap policy), measured |

### 4.4 Files and interfaces (all new code in `trading-bot/live/`)
| File | What it holds | Interface |
|---|---|---|
| `live/kraken.py` (exists) | Kraken Futures: completed candles, instruments, account | + `instrument_steps()`, `positions()`, `account_value()`, `funding_log(since)`, `place_order(coin, qty)` |
| `live/mock_exchange.py` (new) | the same functions on recorded candles and a simulated clock; fills at the bar's close with `config/cost_model.json`'s Kraken futures fee and slippage | the same as `kraken.py` |
| `live/pair.py` (new, from `runner.build_book`) | one pair: its book built as the backtest builds it; `feed(rows)`; `allocation()` after its last bar; `ready()` | used by `portfolio_runner.py` |
| `live/portfolio.py` (new, pure functions) | `load_pairs(pairs.json)`; `targets(value, allocations, weights, prices, n_coins)`; `orders(targets, positions, steps)` | no I/O: unit-tested by hand values |
| `live/portfolio_runner.py` (new) | the hourly loop of 4.2, the replay at restart, the records | `python main.py run_portfolio --run NAME [--portfolio PORTFOLIO_JSON]` |
| `live/tools/pairs_from_portfolio.py` (new) | writes a run's `pairs.json` and copies each strategy's config from a portfolio version | `python live/tools/pairs_from_portfolio.py v8 --run NAME` |
| `live/proof/replay_portfolio.py` (new) | the parity proof for every pair of a run (below) | `python live/proof/replay_portfolio.py --run NAME` |
| `live/runner.py` (exists) | the one-pair live mode, kept as it is | unchanged |

Nothing changes in `core/`, `strategies/`, `execution/`, `risk/`, `data/` or `backtest/` beyond what the live
branch's merge brings.

### 4.5 The configuration and the run's files
```
trading-bot/live_runs/<name>/
  live_config.json        committed  the run's settings (below)
  pairs.json              committed  the portfolio as traded: one line per pair (written by pairs_from_portfolio.py)
  strategies/<key>.json   committed  each strategy's config, a byte copy of the plan's (its sha256 in pairs.json)
  summary.md              committed  status, rewritten every hour: pairs ready and waiting, positions, value, last orders
  run.log                 local      the log, appended by every start
  candles/<COIN>.csv      local      every completed hourly candle fed, warm-up included: what the replay reads
  pairs/<key>/<COIN>.csv  local      each pair's per-bar record (the backtest's PortfolioStateTracker columns)
  coins.csv               local      per hour and coin: each pair's allocation, the target, the position before,
                                     the order (rounded), the fill price and fee, the rounding gap
  account.csv             local      per hour: the account's value, margin used, funding paid since the last hour
```
`live_config.json`:
```json
{
  "portfolio": "strategy_designer_v2/steps_cards/orchestration/combine/portfolios/v8/portfolio.json",
  "portfolio_commit": "<the commit that built it>",
  "coins_share": 25,
  "fetch_interval_seconds": 3600,
  "orders": "off",
  "target": "mock",
  "start_value": null,
  "log_level": "INFO"
}
```
`orders`: `off` | `log` | `on`; `target`: `mock` | `real`. `pairs.json`, one entry per strategy:
```json
{"key": "night9_fallcalmfade_run__074-01.b1.d2_run-break-fade-steep-slide_1d", "weight": 0.2, "bar": "1d",
 "config": "strategies/night9_fallcalmfade_run__074-01.b1.d2_run-break-fade-steep-slide_1d.json",
 "config_sha256": "...", "plan": "03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_...md",
 "required_bars": 61, "coins": ["AAVEUSD", "ADAUSD", "..."]}
```
Live settings never go in `config.json` (research backtests read it), as the live branch already rules.

### 4.6 Tests
| Test | What it shows |
|---|---|
| `test_live_portfolio_targets.py` | targets and orders on hand values: weights, the coin's share, netting two pairs in opposite directions, rounding to the step, no order under one step |
| `test_live_pairs_from_portfolio.py` | v8 gives 15 strategies, 335 pairs, the coins of each common record, configs byte-identical to `find_plan`'s |
| `test_live_portfolio_parity.py` | 3 pairs (one 1d, one 4h, one 1h) on 2 coins, 60 recorded days through the runner on a simulated clock: each pair's record byte-identical to the backtest engine run on the same candles from the same warm-up start (the live branch's parity test, extended) |
| `test_live_portfolio_restart.py` | 30 days, stop, restart (replay), 30 days: records identical to 60 days without a stop; no order sent during the replay |
| `test_live_mock_exchange.py` | fills at the close with the cost model; no candle served before its hour has ended |
| the existing suites | bot suite (from `trading-bot/`), cards' suite, `live/proof/backtest_fingerprint.py` (fixed backtests rerun, file by file) |

### 4.7 The proof that live decides as the backtest (what stage 5 runs)
On the mocked month, the whole of v8 (334 or 335 pairs) through `portfolio_runner.py` with `target: mock`,
`orders: on`. Pass conditions, to be confirmed in stage 5's card:
1. **Decisions:** every pair's per-bar record is **byte-identical** to the backtest engine's on the same candles from
   the same warm-up start (`replay_portfolio.py`): 335 of 335 (or 334, the short pair counted as waiting).
2. **Positions:** on every coin and hour, the position equals the net target computed from those records within one
   step.
3. **Return:** the account's daily return against rule 6 computed from the pairs' records (`combine.py`'s
   arithmetic) on the same days: equal within a tolerance stage 5 sets (the differences: steps, netted costs).

## 5. The build, in small steps, each with its proof (after the operator's go)
| Step | What | Proof | Effort |
|---|---|---|---|
| B1 | merge `live-kraken-futures` into this branch (resolve `.gitignore`; the live runner takes the backtest's gap policy for its bar size, `default_gap_policy`) | bot suite, cards' suite, backtest fingerprint file by file (the allowed differences named: run time, run id, commit), the live parity test | small |
| B2 | `pairs_from_portfolio.py`; v8's `pairs.json` | its test; the 15 configs' sha256 against the plans' | small |
| B3 | `pair.py`, one feed per coin for its pairs, all bar sizes, orders off | the parity test (3 pairs) | medium |
| B4 | `portfolio.py` and the runner's targets and records, orders `log` | unit tests; v8 offline on recorded candles: targets against rule 6 recomputed from the pairs' records | medium |
| B5 | restart by replay | the restart test; the replay's time for a year measured | small |
| B6 | `mock_exchange.py`, orders `on` against the mock | its test; v8 on one recorded month, end to end | medium |
| B7 | Kraken orders | tests with a fake ccxt client; never switched on before stage 4's go | small |

Shared code: only B1 touches files outside `trading-bot/live/`. Merging into master stays the operator's go, per
CLAUDE.md, with these proofs.

## 6. Open questions for the operator
| # | Question | Recommended |
|---|---|---|
| Q1 | Build on your `live-kraken-futures` branch (merge it here) or start again? | merge it (G13) |
| Q2 | The 3 hourly and the 4-hour strategies: on the 16 coins the research tested them on, or on all 25 (Kraken Futures has hourly candles for all)? | the 16: what was tested is what trades |
| Q3 | At a stop: leave the real positions open (a restart resumes them, G7) or close them as your one-pair live mode does? | leave them open; closing and reopening costs twice and differs from the backtest |
| Q4 | A pair whose futures history is shorter than its warm-up (TAO for one strategy, until about mid-February 2027): wait, or warm it on Kraken spot history? | wait (the research's own rule) |
| Q5 | The smallest order: the exchange's step only, or a larger threshold? (with 1,000 USD a coin's share is 40 USD and a 0.1-weight pair at allocation 0.5 is 2 USD, under BTC's 5.52 step: the account size is stage 3's) | the step only; the gap recorded |
| Q6 | The coin's share: 1/25 of the account, fixed for v8? | yes |
| Q7 | Market orders (the backtest fills at the close with a modelled slippage)? | yes; limit orders later if the fills show a cost |
| Q8 | The daily re-base at 00:00 UTC for every coin (rule 6's daily weights), plus the coins whose pairs changed each hour? | yes |

## 7. Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| | | | |

## What this card does not do
It does not choose the account size, the scale or any risk limit (stage 3), the host (stage 4), or the mocked month
and its tolerance (stage 5); it does not change a strategy or the portfolio.
