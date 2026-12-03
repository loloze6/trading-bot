# Stage 2: the bot runs a portfolio

Status: **mechanism design, discussed feature by feature with the operator** (started 2026-12-03). Nothing is built;
nothing in `trading-bot/` changes before the operator's go on the specification (CLAUDE.md, "Shared code needs the
operator's go").
Where: `live_preparation/` (`00_plan.md`, stage 2). Branch `live-prep-bot-portfolio`.

**Scope (the operator, 2026-12-03): this stage builds the bot's capabilities, not its parameters.** Which strategies,
which coins, which weights, how many coins, the account size: all of it is written in the configuration given at
launch, and chosen in stage 3. v8 appears here only as the example the mechanism must be able to run.

How to read this card: part A is the mechanism as a whole (read first); part B takes each feature in turn, in the
order they are to be discussed; part C lists the parked sub-topics; part D records decisions; annex E holds the
measured state of the code that part A reuses.

---

## A. The mechanism, as a whole

### A.1 Business objective, one question
**Can the bot run, in one exchange account, any portfolio the research builds (several strategies, each on several
coins, at fixed weights), with each strategy deciding exactly as its backtest decides, and the account holding on each
coin the position the portfolio's own arithmetic gives?**

### A.2 The idea in five lines
1. The research proved its strategies **one coin at a time**: the backtest's decision unit is one strategy on one
   coin with its own simulated account (a "book").
2. The research made the portfolio **after the fact**, by arithmetic on those books: each book's daily return times
   the strategy's weight, added per coin, then averaged over the coins (`combine.py`, rule 6).
3. So the live bot is built the same way, in **two layers**: below, the backtest's decision units, unchanged, one per
   coin-strategy pair; above, a **portfolio layer** that applies the same arithmetic to their positions and turns it
   into one position per coin on the real account.
4. The line between the two layers is one number per pair: **the pair's allocation** (its book's position over its
   book's value, after its last decision). The units never see the real account; the portfolio layer never decides.
5. Everything else (candles in, orders out, records, restart) is plumbing around those two layers, mostly built
   already on the operator's `live-kraken-futures` branch for one pair.

### A.3 The blocks
```
                launch configuration  (which strategies, weights, coins, venue, mode)
                          │
   exchange ──candles──► [1 Market data]  one hourly feed per coin
                          │  same completed candles to every pair of that coin
                          ▼
                       [2 Pairs]  one per (strategy, coin): the backtest's TradingBot + strategy + simulated book
                          │  each builds its own bar size (1h / 4h / 1d), warms up [3], decides at its bar's close
                          │  out: its allocation
                          ▼
                       [4 Portfolio]  per coin: target = (account value ÷ N coins) × Σ weight × allocation
                          │  out: target position per coin
                          ▼
   exchange ◄──orders── [5 Execution]  per coin: one market order for (target − position), exchange minimum
                          │
                       [6 Clock]  drives 1 → 5 every hour       [7 State]  stop / restart
                       [8 Records]  everything in and out, replayable   [9 Mock exchange + proof]
```

### A.4 Why this shape (and not another)
| Alternative | Why not |
|---|---|
| One bot process per pair, each trading the account | one account holds **one** position per coin; several processes writing the same coin's position overwrite each other; a coordinator is needed anyway |
| One process per coin | the account's value is shared by all coins; a coordinator again |
| Make `TradingBot` multi-coin, multi-strategy | changes the backtest's own decision code: the research's results would no longer come from the code that trades; `TradingBot` refuses several coins on purpose ("a capable multi-symbol path is a separate orchestrator, not this class behind a flag", `core/trading_bot.py:97`) |
| **Two layers in one process (chosen to discuss)** | every pair is the backtest's code, so its decisions can be proven identical by replay (already done for one pair); the portfolio layer is small, new, and testable by hand values |

### A.5 Why each pair keeps its own simulated book (a key point)
A pair's decision depends on its own book, not only on prices: the 0.2 band compares the new target with the book's
**actual** allocation (which drifts with the price); the holding period and the sizing band remember the book's last
bet (`core/trading_bot.py`, `_process_symbol_candle_completion`; `core/holding_period.py`). If the pairs read the real
account instead, a rounding, a fee or another strategy's trade on the same coin would change their decisions, and they
would no longer be the backtest's. So: **each pair runs exactly as in a backtest, on its simulated book; the real
account only follows.** The live branch already does this for one pair (its "local book" beside the "real book").

### A.6 What is reused, what is new
| Block | Reused (where) | New |
|---|---|---|
| 1 Market data | `live/kraken.py` `fetch_completed_candles`; `DataManager.ingest_completed_rows` → `CandleBuilder` (live branch) | one fetch per coin handed to all its pairs |
| 2 Pairs | `live/runner.py` `build_book` (live branch): the backtest's classes, costs, band, gap policy; `TradingBot`, `AdvancedStrategy` unchanged | many pairs in one process |
| 3 Warm-up | `run_backtest`'s rule (2 × `required_bars`, cut-off, check on a copy) as the live branch applies it | the outcome per pair when not ready (B.3) |
| 4 Portfolio | `combine.py` rule 6's arithmetic | the target per coin, live |
| 5 Execution | nothing (orders are off on the live branch; this branch's Binance code is removed by the merge) | orders on Kraken Futures |
| 6 Clock | the live branch's polling loop | one loop for all coins |
| 7 State | the live branch: restart = warm up again, book restarts flat; stop closes the book | to discuss (B.7) |
| 8 Records | the live branch's run folder (`candles.csv`, `local_book.csv`, `summary.md`) | per coin: targets, orders, fills |
| 9 Mock + proof | the live branch's replay proof (byte-identical book on recorded candles) and its injectable clock | a mock exchange with orders; the proof over many pairs |

---

## B. The features, one by one (to discuss in this order)
Each feature: what it is, the mechanism proposed, what it reuses, the choices, the recommendation. Status: **to
discuss** until the operator rules; then **agreed** with the date. Details below a feature's mechanism are parked
(part C) until the feature is discussed.

| # | Feature | Status |
|---|---|---|
| B.0 | The base: the live branch merged | agreed (Q1, 2026-12-03); the merge itself is step 1 of the build |
| B.1 | The launch configuration: what runs | **to discuss first** |
| B.2 | Market data and bars | to discuss |
| B.3 | Warm-up | to discuss (the operator's questions answered below) |
| B.4 | From the pairs to one target per coin | to discuss (the share 1/N agreed) |
| B.5 | Execution: orders | to discuss (market orders, exchange minimum agreed) |
| B.6 | The clock: when each thing happens | to discuss |
| B.7 | State: stop and restart | to discuss |
| B.8 | Records | to discuss |
| B.9 | The mock exchange and the proof | to discuss |

### B.1 The launch configuration: what runs
**What it is.** One file, given at launch, that says everything the run does; nothing about a portfolio is written in
the code. Today the live branch takes one strategy file and one coin on the command line (`run_live --strategy PATH
--symbol BTCUSD`) and its settings in `live_runs/<name>/live_config.json`.

**Mechanism proposed.** The same run folder and `live_config.json`, extended with a list of strategies:
```json
{
  "venue": "krakenfutures",
  "target": "mock",
  "orders": "off",
  "coins": ["BTCUSD", "ETHUSD", "..."],
  "strategies": [
    {"name": "074-01.b1.d2_run-break-fade-steep-slide_1d",
     "config": "strategies/074-01.b1.d2_run-break-fade-steep-slide_1d.json",
     "bar": "1d", "weight": 0.2, "coins": "all"},
    {"name": "092-01.e1.e1.e1_long-run-pause-continues_4h",
     "config": "strategies/092-01.e1.e1.e1_long-run-pause-continues_4h.json",
     "bar": "4h", "weight": 0.1, "coins": ["BTCUSD", "ETHUSD"]}
  ]
}
```
- `coins`: the run's coins; their number N gives each coin's share (1/N, agreed). Any number.
- each strategy: its config file (a byte copy in the run folder, as the live branch copies it), its bar size, its
  weight, its coins (`all` = the run's coins, or a list). The pairs are every (strategy, coin) so listed.
- `orders`: `off` (decide and record only) | `log` (orders computed and written, not sent) | `on` (sent).
- `target`: `mock` | `real`.

**How a research portfolio becomes this file.** A small tool reads a portfolio version (`portfolio.json`: keys and
weights), finds each strategy's config as the research does (`common_record.find_plan`), and writes the file; the
coins are a stage 3 choice given to the tool. The file is what trades; the tool only saves typing.

**Choices.**
| Option | For | Against |
|---|---|---|
| (a) one file listing strategies, weights, coins (above) | everything visible in one place; any portfolio, any coins; no link to the research's folders at run time | a tool is needed to write it from a portfolio version |
| (b) the file names a `portfolio.json` and the bot reads the research's folders | no copy | the live bot depends on the research's repository layout; a later research change would change what trades |

Recommended: **(a)**.

### B.2 Market data and bars
**What it is.** Each pair needs the completed candles of its coin at its bar size (1h, 4h, 1d), on the exchange it
trades.

**Mechanism proposed.** Every hour, for each coin of the run: fetch the completed hourly candles since the last one
fed (one request per coin), record them, and give the same rows to every pair of that coin; each pair's own
`CandleBuilder` closes its 1h, 4h or 1d bar and the pair decides (the live branch's path, unchanged:
`ingest_completed_rows`). Hourly to daily on Kraken Futures was measured exact on the live branch (913 of 913 days).

**Choice.** One hourly feed per coin shared by its pairs (recommended: one request per coin and hour, one source of
truth per coin), or one feed per pair (simpler code, up to 15 identical requests per coin).

Parked: spot versus futures candles (topic 09, known and accepted); a candle missing or revised (the gap policy
applies as in backtests); exchange rate limits.

### B.3 Warm-up (the operator's question: how is it done, what happens if a strategy is not warmed)
**How it is done today, everywhere the same rule:**
- A strategy needs `required_bars` bars before it can decide (the bot's own count, `AdvancedStrategy.required_bars`).
- Before the first bar it trades, the bot feeds it **2 × `required_bars`** earlier bars **without trading**
  (`run_backtest`, `warmup_prefetch`; `TradingBot.warmup_cutoff_timestamp`). Why twice: a component is ready after
  `required_bars`, and its standardisation needs a history of its own values after that; twice is the bound proven in
  `run_backtest`'s docstring.
- At the first traded bar, readiness is checked on a **copy** of the strategy (checking the real one moves its state).

**What happens when a strategy is not warmed, today:**
| Where | Rule |
|---|---|
| The research (`common/data_use.md`, section 3) | **before** running, a coin's window is left out when the coin's history does not cover the warm-up; the reason is counted |
| The backtest engine | if the copy is still not ready at the first traded bar, the run **stops** (`core/backtester.py:367`) |
| The live branch (one pair) | the whole run **refuses to start** (`SystemExit`, `live/runner.py`, `warm_up`) |

**Proposed for the portfolio: one rule, the research's.** At start, each pair is warmed from its coin's history; a
pair whose history does not cover its warm-up, or which is not ready after it, is **left out**: it does not trade, it
counts as allocation 0 in its coin's target, and the reason is written in the run's summary. The other pairs run. It
is checked again at each start (a restart after the history has grown includes it). Not a refusal of the whole run:
one short coin (TAO for one strategy, today) must not stop 334 other pairs.

Example (v8 today): one pair of 335 would be left out (one daily strategy needs 962 days on TAO; Kraken's TAO
perpetual has 889).

### B.4 From the pairs to one target per coin (the share 1/N agreed)
**What it is.** The research's portfolio arithmetic, written as a position: on coin c,
`target_c = (account value ÷ N) × Σ over c's pairs of (weight × allocation)`, in USD; ÷ the price: in coins. N is the
number of coins in the launch configuration (agreed, Q6).

**Example.** Account 10,000 USD, N = 25: BTC's share is 400 USD. On BTC, strategy X (weight 0.2) holds allocation
+0.8 and strategy Y (weight 0.1) holds −0.5: Σ = 0.16 − 0.05 = 0.11; target = 400 × 0.11 = +44 USD long BTC. X and Y
partly cancel: one position of +44, not +64 and −20 (and one order, not two).

To discuss later in this feature: which account value is used (B.6 says when it is read).

### B.5 Execution: orders (market orders and the exchange minimum agreed)
**What it is.** Bring each coin's real position to its target: one **market** order for (target − position), rounded
to the exchange's own minimum step; no order when the rounded difference is zero (agreed, Q5, Q7). On Kraken Futures:
the linear perpetual `PF_<COIN>USD`, 1 contract = 1 coin.

Parked until discussed: an order refused or partly filled; the account's margin; reduce-only.

### B.6 The clock: when each thing happens (the operator did not understand Q8; said simply here)
**The question.** Prices move every hour, so even with no new decision, each coin's position slowly stops matching
its target (its value moves, the account's value moves). When do we recompute the targets and send orders?

**Example.** At 00:00 BTC's target is +44 USD and the position is +44. By 15:00 BTC rose 5 %: the position is worth
+46.2, no strategy decided anything. Do we sell 2.2 USD of BTC at 15:00?
| Option | Rule | For | Against |
|---|---|---|---|
| (a) every hour, every coin | recompute all targets each hour, order where the difference reaches the minimum | one rule, simplest | many tiny orders (costs) that the research never paid: within a day, its books just drift with the price |
| (b) **a coin when one of its pairs decided, and every coin once a day at 00:00 UTC** | within a day positions drift, as the research's books do; once a day every coin is reset to its share, as the research's daily weighting does | matches the research's arithmetic (a daily return per pair, weighted each day) | two triggers instead of one |

Recommended: **(b)**, because it is what the research's returns assume. To confirm by measuring both on recorded
candles in the mock (the number of orders and the gap to the research's portfolio).

### B.7 State: stop and restart (the operator's question: what is done now)
**What is done now: close.** The backtest closes every position at the end of each 4-month window
(`BacktestEngine._end_of_backtest` → `TradingBot.stop`); the live branch closes its simulated book's position at a stop
(operator 2026-11-17: "close for security"; no real order exists yet), and a restart warms up again and starts the
book flat.

**What a portfolio adds.** With real money and many pairs, a stop can be wanted (an update, a host restart) or not (a
crash). The choices are about two things, to discuss together:
- at a stop: close the real positions, or leave them;
- at a restart: start every pair flat again (today), or resume every pair exactly where it was.
A first idea for "resume": every candle fed is recorded; at restart every pair is rebuilt by feeding them again
(the code is deterministic), so its state is exactly the uninterrupted one, with no change to the strategy classes.
To discuss.

### B.8 Records
What the run writes so that a reader can audit any hour and replay it: the candles fed, each pair's per-bar record
(the backtest's own columns), each coin's target, position, order and fill, the account's value. Builds on the live
branch's run folder. To discuss after B.7.

### B.9 The mock exchange and the proof
A mock with the exchange's interface (candles from recorded files on a simulated clock; fills at the close with the
backtest's cost model), so the whole bot runs a past month in hours: stage 5's instrument, and the build's tests.
The proof: every pair's record byte-identical to the backtest engine on the same candles from the same warm-up start;
each coin's position equal to its target within the exchange minimum. To discuss last.

---

## C. Parked sub-topics (not discussed yet)
| Topic | Belongs to | Note |
|---|---|---|
| Account-level risk limits (a stop on a fall, a cap on exposure) | stage 3 | the risk gate exists per pair, off; nothing added without the operator's ask |
| Funding paid: recorded per coin and day | B.8 | `01_funding_check.md`: about 1.2 points a year on v8 |
| Order refused, partly filled, exchange down | B.5 | |
| Margin, leverage, the account's currency | B.5 / stage 3 | |
| Exchange rate limits for many coins | B.2 | one request per coin and hour |
| Spot candles in the research, futures candles live | B.2, topic 09 | accepted; 5 decisions in 321 days differ |
| The research's 4-month windows restart flat; live is continuous | B.9 | the proof compares against one backtest window over the same span |
| Aux feeds live (refused today on the live branch) | B.2 | no v8 strategy needs one |
| Limit orders | B.5 | market orders agreed |
| Notifications, monitoring, a viewer | topics 12, 14 | |
| Hosting | stage 4, topic 11 | |
| Replacing a traded portfolio by a newer version | `00_plan.md` | rule to write before stage 6 |
| Real fees and slippage against the modelled ones | B.8 | recorded beside the books' |

## D. Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | Stage 2 builds capabilities, not parameters: coins, strategies, weights, sizing and account size come from the configuration at launch (stage 3 chooses them) | the operator | "this session is to develop the bot capabilities (step 2), not to parametrize it" |
| 2026-12-03 | Q1: build on the `live-kraken-futures` branch, merged | the operator | "Yes merge" |
| 2026-12-03 | Q5: the smallest order is the exchange's own minimum | the operator | "Exchange own minimum" |
| 2026-12-03 | Q6: each coin's share is 1/N, N the number of coins in the run (any number) | the operator | "1 on number of coins parallelized (can be 25 or more or less)" |
| 2026-12-03 | Q7: market orders | the operator | "Market order" |
| 2026-12-03 | The way of working: mechanism first, then feature by feature, sub-topics parked | the operator | "a slow deep thinking from high-level mechanism design reusing what we have, feature per feature discussion with a list of parked topics" |

## E. Annex: the current state, measured (2026-12-03)

### E.1 The research's backtest (the reference)
`04_backtest/helper/run_backtest.py` → `trading-bot/backtest/run_protocol.py` → `core/launcher.py` `run_backtest` (one
coin, one window) → `BacktestEngine` → `TradingBot._process_symbol_candle_completion` per bar.
| Aspect | What it does |
|---|---|
| Unit | one strategy, one coin, one 4-month window; book starts at 1,000, flat; closed at the window's end |
| Config | `AdvancedStrategy(config_path)`; the 0.2 band from `config.json` unless overridden; `strategies.sizing` → `ForecastManager`; `strategies.min_holding_bars` → `HoldingPeriod` |
| Venue, costs | `("kraken", "perp")` → `backtest/venue_resolver.py`: Kraken spot prices as a proxy, Kraken futures fee 5 bps and per-coin slippage (`config/cost_model.json`), no funding |
| Bars | the plan's bar size; files `local_data/kraken_<COIN>_<bar>.csv` |
| Warm-up | 2 × `required_bars`, holdout guarded; not ready → the run stops |
| Portfolio | none in the engine: `combine.py` after the fact |

### E.2 This branch's live path (`main.py run_bot`)
One strategy (`strategy_config.json`), one coin (`TradingBot` refuses more, `trading_bot.py:97`), Binance margin
(`execution_handler.py`), no warm-up (`launcher.py:372`, a TODO), no usable records (no tracker passed,
`trading_bot.py:678`, `:744`), no test. Not usable for a portfolio; the merge replaces it.

### E.3 The live branch `live-kraken-futures` (2026-11-18, not merged)
`trading-bot/live/`: one pair per process on Kraken Futures `PF_`; completed hourly candles → bar; the backtest's
classes for the book; warm-up 2 × `required_bars`, readiness on a copy; orders off; restart = warm up again, book flat;
stop closes the book; replay proof byte-identical (60 simulated days); backtest unchanged (24 of 24 files). Real run:
1 bar decided, then stopped (2026-11-18). Shared files it changes: `core/launcher.py`, `core/trading_bot.py`,
`data/data_manager.py`, `execution/execution_handler.py`, `execution/portfolio_info.py`, `main.py`,
`config/settings.py`, `requirements.txt`.
**Merge onto this branch, measured** (`git merge-tree`, base `5a24022249a`): one text conflict (`.gitignore`); it
does not run as merged: `live/runner.py` imports `DEFAULT_GAP_POLICY`, replaced on master by
`default_gap_policy(interval_seconds)` (`core/launcher.py:622`). With that line adapted on a scratch copy: live tests
6 of 6 pass.
| Bot suite (pinned venv, 2026-12-03) | Passed | Skipped | Failed |
|---|---|---|---|
| This branch | 1,702 | 8 | 0 |
| The merged tree (scratch copy outside git, gap line adapted) | 1,700 | 16 | 0 |
The 8 extra skips are not explained yet (likely tests needing the repository); the merge step reruns on the real
merge and explains every difference.

### E.4 The example portfolio v8 in the bot
| Check | Result |
|---|---|
| Configs found (`find_plan`) and loaded by `AdvancedStrategy` | 15 of 15, unchanged; no aux feed |
| Bar sizes | 11 daily, 3 hourly, 1 four-hour |
| Sizing, band, holding | all `vol_target` (`max_allocation` 2); no band override; holding 1 to 72 bars (one none) |
| Pairs in the research's common records | 335 (hourly and 4-hour strategies on the 16 coins with hourly data) |
| Warm-up | daily 122 to 962 days; 4h 120 days; 1h 120 days (two), 790 days (one) |
| Kraken Futures history | covers 334 of 335 pairs today (TAO short for one strategy) |
| Exchange minimum steps at today's prices | 0.003 USD (PEPE) to 7.16 USD (ZEC); BTC 5.52 |

## What this card does not do
It does not choose the strategies, coins, weights, account size or risk limits (stage 3), the host (stage 4), or the
mocked month (stage 5).
