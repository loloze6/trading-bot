# Night of 2026-12-18, session B: the market layer reworked (the run's own coins, raw)

Branch `night20261218-market-raw`, from `night20261217-market-layer` (`6be27ad047c`). Brief:
`runs/night_20261218/prompts/00_common.md` and `B_market_raw.md` (working branch `ccr-6624e33e-aakrpv`). Times in UTC.

## State (updated at each stage; read first when resumed)
- **Done (10:50 UTC):** stages 1 to 7; items D1, D3, D4, D7, G; the approval list; the known gaps K1 to K5; the final
  message to "@parent". The usage limit stopped the session 03:37-05:40 and 07:15-10:40.
- **Running:** nothing. **Open:** stage 7's P3 before costs with the hourly strategy reading the other coins (cause
  not found); K5's first wish to ask again with the fixed harness.

## The need (re-read at each stage)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

**This session's own need:** a component receives the RAW data of the coins of its run's own list (each coin's close
and volume; the whole candle if it costs little), in backtest and live alike, and does the aggregation itself; live
fetches no coin it does not already trade.

The operator (verbatim): "Ah so it is reading pre-aggregated data. I would have prefer the component to have raw data
of the market (coin in used in the backtest/live traded list of coin) - at least the close / volume for each coin, even
better of all ohlcv. And then make the aggregation into the component itself. It would have allowed much more
flexibility. [...] If we woudl focus on traded coins only, we could avoid the "now also fetches the other market coins,
13 more calls an hour" because the bot already fetches the closed candles of its own coins." On the bot: "it should be a
layer correctly designed in the backtest bot itself (! This part is used everywhere, even in live so ask agent to be
careful on implem and keeping standardization, clean and structure we have in current code)". On live: "we do not need
watched paper run - look at live trading steps we did for current bot version (baxktest on server, mock, etc..) we just
need to do the same".

**Outcomes expected (written before):** (a) built and proven: strategies that read nothing give the same files; the
old three values reproduced by components from the raw data; live without another fetch; then the four market research
runs; (b) designed, the build larger than a night: the design for the operator, the backtest side built if sound in
itself; (c) a blocker: named.

---

## Stage 1. The picture: how a single-coin backtest can know its run's list (23:35-23:50)

The engine runs **one coin per call**; today no call knows the other coins of its run. Every research and record path
goes through **one function**, step 4's `protocol()`:
| Case | Its list | Where the list lives today | How the engine is called |
|---|---|---|---|
| A research run (step 4, `run_idea`, `--data-use 2`) | the run's 12 drawn coins (`data_use.json`, `research_coins`) | `04_backtest/helper/run_backtest.py` `main()`: `symbols` (l. 333), from the plan's `data-instruments`, `--coins` or `--data-use` | `parts()` → `protocol(python, symbol, bar, folds)` builds `{'symbols': [symbol], ...}` (l. 127-140) → `run_protocol.py` (`trading-bot/backtest/`) → `core/launcher.run_backtest(config, symbol, ...)` once per window |
| The unseen test (`orchestration/unseen_test`) | the plan's coins, or its unseen coins (`--coins`) | the same `main()` (it calls step 4's helper) | the same |
| A common record (step 9, `orchestration/common_record`) | the 25 portfolio coins (`coins.portfolio_group()`) | `common_record.record_one` → `backtest(plan, python, dest, windows, coin_list)` (l. 96) | `rb.protocol(python, syms[c], bar, None, windows)` per coin, `rb.run_part` |
| A final test (step 12, `orchestration/combine/helper/final_test.py`) | the final coins (`coins.FINAL`) | `run_book` → `common_record.backtest(..., coin_list)` | the same as the common record |
| The live portfolio (`trading-bot/live/`) | its coins (`portfolio.json`, `coins`; `live/portfolio.py` `Portfolio.coins`) | `live/portfolio_run.py` `Start` (one `Slot` per strategy × coin), `live/portfolio_paper.py` (fetches each coin's closed candles every hour) | `live/instance.py`: one `DataManager(mode="live")` per instance; backtest mode (`live/proof/portfolio_proof.py`) calls `run_backtest` per instance |

The wrapper (`run_protocol.py` `main`, l. 2565, 2748) loops `for symbol in protocol["symbols"]: for window in
windows: run_backtest(...)`; `run_backtest` (`core/launcher.py` l. 583) builds a `BacktestEngine([symbol], ...)`;
`BacktestEngine.load_data` (`core/backtester.py` l. 262) registers only the feeds a component declares
(`consumes_feeds` → `required_feeds`, D-146). The night before's market feeds got their coins from
`config/market.yaml` (the 25 portfolio coins), not from the run.

**Findings:**
1. The list exists in every case at the caller (step 4's `symbols`, the common record's and final test's `coin_list`,
   the portfolio's `coins`), and one function builds every research call (`run_backtest.py` `protocol()`): carrying the
   list is one field of the protocol (`coin_list`), passed by the wrapper to `run_backtest`, then to the engine, then
   to the feed's factory. Live: the portfolio's coins, already in the `Start` and the paper loop.
2. Live already holds the closed candles of every coin of its list (it trades them): no fetch is needed.
3. The bot's one mechanism for other data is the aux feed (registry, four declarations, the causality guard); a feed
   is one column per name; the whale feeds show the precedent "one fetcher, several columns".
4. A component sees the strategy's buffer as a frame (`RollingBuffer`, columnar for float columns): columns per other
   coin are read as arrays, no new interface. Components do not know the run's bar (`SubStrategyComponent`).

---

## Stage 2. The design (before code; 23:50-00:10)

### The business definition first (for `common/`: `run_coins.md`)
**The market of a run is the coins of the run's own list: the coins the run trades.** A strategy on one coin reads its
coin's own bars, as today, and the bars of the other coins of its run's list, each coin as it traded, raw.
| Run | Its list (its market) |
|---|---|
| a research run | its drawn coins (12 with `--data-use 2`) |
| a common record | the 25 portfolio coins |
| a final test | the final coins (7 today) |
| the live portfolio | the portfolio's coins (12 for v8, 24 if the next version trades them) |
**Consequences, named plainly:** (1) a measure of the market must hold for any list size (12, 25, 7, 24): a share, an
average or a rank, never a count or a sum over coins; (2) on a short list a result is noisier (an average over 7 coins
moves more than over 25), and the same idea gives other numbers on another list: a run's result is about its list;
(3) the market of a research run and of the live portfolio are not the same coins: an idea found on 12 drawn coins is
tested again on the 25 (common record) and the final coins, as every idea is.

### What a component receives
Per other coin of the list, at the run's bar: **its candle (open, high, low, close, volume)** if the measure below shows
it costs little over close and volume, else close and volume. In columns `other_<field>_<k>` (`other_close_1`,
`other_volume_1`, ...), k = the coin's place among the other coins in the list's order: **a component reads all k
together and never knows a coin's name**; the run's manifest says which coin each k is (audit). The traded coin's own
bars stay the strategy's own row (`close`, `volume`...): the market of a bar is the coin's own row plus the others.
- One shared helper reads them as a matrix (bars × coins) for a component: `other_coins(data, "close")`.
- A coin with no bar at a bar (not listed yet, in its first 90 days: `data_use.md`'s rule "never used: thin, erratic
  prices"; an hour without a trade; its file ended; days outside its file's coverage): its columns are empty (NaN)
  there. The component decides what an empty value means (the components below: the coin does not count).

### Options compared
| | A. One feed family, columns per other coin (recommended) | B. One feed, a packed value per bar | C. The DataManager replays the other coins as symbols |
|---|---|---|---|
| What | `other_coins` declared once in the registry (window BAR, delay 0, agg last, fill none); at load it expands to one registered column per other coin and field, one fetcher behind them (the whale precedent) | one column holding an array per bar | each other coin a symbol of the engine; a new strategy method returns them |
| Gain | the bot's one mechanism, its causality guard per column; float columns: the buffer stays columnar; visible in `bars.csv` | one name | the most general |
| Effort | the list carried (5 small changes), a family expansion in `load_data`, one fetcher | the buffer, `bars.csv` and the guard handle objects: several shared changes | the replay loop, `TradingBot`, live instances: several nights |
| Risk | low: new code runs only for a strategy declaring `other_coins`; cost grows with the list (measured below) | high: the buffer's columnar path falls back for every bar | high: the hot path of every strategy |
**Recommended: A.**

### The night before's shared change (a feed on the run's bar, `BAR`): kept
It is exactly what the raw columns need (a row stamped T holds the bar T of the other coins, window one bar); it is
kept and used by the family. What changes in `load_data`: a feed declared as a family receives the run's list
(`coin_list`) and is registered column by column. A strategy that declares no feed is untouched (D-146, unchanged).

### The list carried (shared code, each change a pass-through)
`run_backtest.py` `protocol(..., coin_list)` → the protocol's `coin_list` → `run_protocol.py` →
`launcher.run_backtest(..., coin_list=)` → `BacktestEngine(..., coin_list=)` → the family's factory. A strategy that
reads `other_coins` with no list given is refused (fail loud: a market of one coin would be silent). The traded coin
need not be in the list: the other coins are the list minus the traded coin.

### Time alignment
A row stamped T (a bar's start, on the epoch grid as `CandleBuilder`) holds each other coin's bar T, built from its
file at the largest file bar dividing the run's bar, by `CandleBuilder` (the price's own path, its coverage and holdout
seal guards): closed by T + bar, the close of the traded coin's bar T. Attached by the feed path (delay 0, window one
bar, backward join, the causality guard refuses a row whose bar ends after the traded bar's close). A coin's bar at an
instant where the traded coin has no bar is not seen (the strategy decides on the traded coin's bars only). Hourly and
daily: each from the files of its own bar, as the price. Warm-up: the family is read over the same span as the price
(warm-up included).

### What a component measures from them (the three old values, now components)
A coin's move over a bar = log(close at this row / its close at the previous row), both present; else the coin does
not count at this row. The market's move = the average move of the coins counted (the traded coin and the others);
the coin's rank = the share of the other counted coins whose move is below the coin's (a tie half). **Where this
differs from the night before (named, counted in stage 4):** the old market measured each coin's move from its own
previous bar (up to 30 days back after a hole) and counted a coin from its 91st day on the traded coin too; the new one
measures every coin over the traded coin's own bar (the same span for all: the rank compares like with like), and a
coin with a hole at either row does not count there. Identical wherever no coin of the list has a hole at the row or
the row before.

### Live
The list is the portfolio's coins; their closed candles are already fetched every hour (`fetch_completed_candles`)
and recorded (`candles/<COIN>.csv`). An instance whose strategy reads `other_coins` is given the other coins' rows
built by the **same function** from those candles, pushed once the bar has ended (the night before's `push_feed_rows`,
kept). The extra fetch of the market's coins is removed. **A late candle of another coin:** the hour's decision is not
delayed; the instance sees that coin's columns empty at that bar (as a hole in the backtest: the coin does not count
at that row and the next); the backtest, made later, has the bar: the one difference, written in
`02_market_data.md`. A late candle of the traded coin: unchanged (no decision that hour).

### Removed (obsolete)
`config/market.yaml`, `data/market.py`'s aggregation (`market_columns`, `moves`, the market's definition),
`MarketFetcher`, the three feeds `market_return`, `market_coins`, `coin_rank`, the live extra fetch, the cards' test
`common/test_market_coins.py`; their rows in `data_available.md` and the catalogue become the new ones.

### Why this can't leak (the note)
A row stamped T holds each other coin's bar T, read from its file by the price's own path (coverage, holdout seal
guards) and built by `CandleBuilder`: closed by T + bar, when the strategy decides on its own bar T. Whether a coin has
a value at T depends only on its file (its first day before T, its bar at T). The list is fixed before the run by its
caller (drawn, the portfolio group, the final group, the portfolio). The feed path's causality guard refuses a row
whose bar would end after the traded bar's close. Tested: cutting the other coins' files after a day changes no value
and no decision before it.

### The measure of the cost (stage 3, before the field set is fixed)
A daily and an hourly window of a strategy reading the 24 other coins: time and memory with close and volume, and
with the whole candle; `bars.csv` size. Decision rule (written before): the whole candle if it costs less than a
quarter more time and memory than close and volume.

---

## Stage 3. The build (00:00-00:20 UTC; commits `a32f3d6902c`, then two more)

| File | What | New or changed |
|---|---|---|
| `trading-bot/data/other_coins.py` | the definition and the read: the other coins of a list (`others`), their columns (`column`, `columns`), a coin's bars by the price path (`coin_bars`, at the traded coin's file bar), bars from any completed candles (`bars_from_rows`, live), a coin's first used day (91st), the run's frame (`other_coins_frame`: every bar of the grid, a row of empty values where no other coin traded) | new (replaces `data/market.py`) |
| `trading-bot/data/fetchers/other_coins_fetcher.py` | `OtherCoinsFetcher`: the frame as one feed family; names its columns and which coin each k is | new (replaces `MarketFetcher`) |
| `trading-bot/data/feed_registry.py` | `FEED_FAMILIES`, `OTHER_COINS` (window `BAR`, delay 0, agg last, fill none); the three market feeds removed | changed |
| `trading-bot/core/backtester.py` | `BacktestEngine(coin_list=)`; `load_data`: a family gets the run's bar, list and file bar, and each of its columns is registered; refused with no list; the manifest's `feeds.other_coins` (k → coin) | changed |
| `trading-bot/core/launcher.py` | `run_backtest(coin_list=)`, passed to the engine | changed: 2 lines and the docstring |
| `trading-bot/backtest/run_protocol.py` | the protocol's `coin_list` handed to every `run_backtest` call; absent: nothing changes | changed: 2 lines |
| `trading-bot/data/data_manager.py` | the per-bar join: the float feeds of one pre-merged frame joined in one lookup (`_asof_lookup_many_with_causality_guard`, the same values and refusals as one per column); live: a pushed feed's grid computed once per push | changed (speed; found needed: 50 s → 7.6 s for a daily year with 24 other coins) |
| `trading-bot/strategies/strategy_components.py` | the old three components rewritten on the raw columns + `CoinsMovingTogetherComponent`, `CoinBehindLeadersComponent`; shared `other_coins`, `coin_moves`, `market_moves` | changed (the night before's section replaced) |
| `trading-bot/live/instance.py`, `portfolio_run.py`, `portfolio_paper.py`, `portfolio.py`, `proof/portfolio_proof.py` | the other coins from the portfolio's own candles (no extra fetch: `market_coins`, the `extra` fetch, `extra_rows` removed); the instance registers a family column by column; the proof registers it as the engine | changed |
| `strategy_designer_v2/.../04_backtest/helper/run_backtest.py`, `orchestration/common_record/helper/common_record.py` | every wrapper call's protocol carries the run's list | changed: a parameter each |
| removed | `config/market.yaml`, `data/market.py`, `data/fetchers/market_fetcher.py`, `tests/test_market_layer.py`, `common/test_market_coins.py` | git keeps them |
| tests | `tests/test_other_coins.py` (19), `tests/test_live_other_coins.py` (8, from `test_live_market.py`), the 5 specs, the harness (synthetic and real other coins), two registry counts | |

**Found by the live proof and fixed (not a patch: one rule):** the engine read the other coins from the largest file
dividing the bar (the daily file) while the traded coin was built from hourly candles (`fetch_interval_seconds=3600`):
the same day's volume summed differently in the last digits (7408.80205789 against 7408.802057889999). Rule: the other
coins are read at the traded coin's own file bar (`file_bar_seconds`, the run's DataManager's).

### The cost of the raw candle, measured (ETH, the 25 portfolio coins as the list: 24 other coins)
| Run | close and volume | the whole candle | more |
|---|---|---|---|
| daily, 2022 (365 bars + warm-up) | 7.6 s, 257 MB, `bars.csv` 238 KB (99 columns) | 7.6 s, 265 MB, 385 KB (171 columns) | +0 % time, +3 % memory |
| hourly, 2022-01..04 (2,880 bars + warm-up) | 31.3 s, 437 MB, 1.85 MB | 34.5 s, 472 MB, 2.98 MB | +10 % time, +8 % memory, +61 % `bars.csv` |
**By the rule written before (less than a quarter more time and memory): the whole candle.** The record grows with
the list (120 columns for 24 other coins); step 4 keeps `bars.csv` gzipped. (Measured beside the reruns: times are
indicative.)

## Stage 4. The proofs

### (d) The night before's three values, from the raw data (scratch `repro/`)
Two checks, the 25 portfolio coins as the list, each coin as the traded coin, old values from the base code (worktree
of `6be27ad047c`, `data/market.py`'s `market_frame`):
1. **Completeness: the old definition recomputed from the raw columns alone** (the family's frame and the traded
   coin's bars; a coin's move since its last bar up to 30 days, the 91st-day rule on every coin) against the old
   `market_return`, `market_coins` and `coin_rank`:
   | Bar, span | Old rows | Identical (all three) | Different |
   |---|---|---|---|
   | 1h, 2024-01..06 | 108,925 | **108,925** | 0 |
   | 1d, 2019-01..2025-10 | 62,400 | **61,992** | 408, each on a coin's 91st day: its first move used its 90th day's close, a day the raw layer never shows (`data_use.md`: never used) |
   The raw layer holds everything the old values were made of.
2. **The components as built** (the simpler definition of stage 2: every coin's move over the traded coin's bar,
   computed on the strategy's own rows) against the old per-bar values, at the traded coin's bars:
   | Bar | Bars | Market move identical | Rank identical | Differences, by cause |
   |---|---|---|---|---|
   | 1d | 46,157 | 44,330 (96.0 %) | 45,862 (99.4 %) | market: the traded coin in its first 90 days (old: not counted; now always counted) 1,498, another coin with a hole at the row or the row before 327, the traded coin's own hole 2; rank: another coin's hole 293, own hole 2; **unexplained 0** |
   | 1h | 101,689 | 92,716 (91.2 %) | 95,157 (93.6 %) | market: another coin's empty hour 7,027, the traded coin's first 90 days 1,555, own hole 391; rank: another coin's empty hour 6,241, own hole 291; **unexplained 0** |
   The traded coin's first 90 days are never traded (`data_use.md`), only read as warm-up. The hourly gap is the
   choice "a coin with no bar at the row or the row before does not count there" (the old market counted its move
   since its last trade, over a longer span than the others'). Both are definitions a component can now choose: the
   old one needs a component reading 30 days of rows (720 hourly) back: possible, not built (simplest first).

### The live path and session C's design for an outside series (`common/extra_series.md` section 5, branch `night20261218-data-mechanism`, `54a64e3f2ba`): compatible
1. **The same push path:** the other coins' rows reach an instance by `DataManager.push_feed_rows`, are bucketed by
   `_feed_on_grid` and joined by the backtest's causality guard, exactly the path section 5 uses for a series.
2. **The same record without a `feeds/` folder:** the other coins are the portfolio's own coins, whose candles every
   session already records (`candles/<COIN>.csv`); the replay (`portfolio_proof.py`) rebuilds the rows from them with
   the same `OtherCoinsFetcher` (`rows_of`). A fetched series would add its own `feeds/` folder; nothing here conflicts.
3. **Its declarations:** in C's terms the family is **per coin** (keyed by the traded coin) with the **cadence of the
   run's bar** (built from candles the cycle already holds: no fetch, so C's "the cycle calls the feed's fetcher" does
   not apply to it).
4. **What would change with C's four later changes:** a `scope` and `cadence` entry for `other_coins` beside its four
   declarations; `live/portfolio.py`'s acceptance would read "a family built from the run's candles, or a feed with a
   live source" instead of "a family"; nothing else.
5. **Shared ground already done here:** the live attach computes a pushed feed's grid once per push (not per bar), and
   the family's backtest frame has a row at every bar of the grid, so after the other coins' files end a bar is empty,
   as live (D7's rule, for this family).
6. **Session C's D6 design (section 4b, option 1: a daily series read on hourly bars from the first bar ending at or
   after its known-at time)** lives in the same mechanism: the other coins' family declares a window of one bar of the
   run (`BAR`), so its rows always fit their bar and take today's bucket path, which option 1 leaves unchanged; option 1
   adds a branch only where a feed's window exceeds the bar. No conflict either way.

### For the merge with session C's branch: what this branch changes in `trading-bot/data/data_manager.py`
| Function | Change |
|---|---|
| `_asof_lookup_with_causality_guard` | now a one-column call of the next one (same values, same refusal) |
| `_asof_lookup_many_with_causality_guard` | new: several columns of one pre-merged frame joined in one lookup |
| `DataManager.__init__` | `_live_grids` (a pushed feed's rows on the grid, per push); `_enrichment_arrays` keyed by the frame's key (was by key and column) |
| `DataManager._attach_aux_columns` | backtest: consecutive float feeds of one frame batched (`flush`); live: the pushed grid computed once per push and joined by the array lookup |
| `DataManager.push_feed_rows` | docstring only |
Session C's `accrue_on_grid` (D2/D5) is in `_feed_on_grid`'s neighbourhood, which this branch does not change.

### (a) Strategies that read nothing: the same files (scratch `rerun.py`, `cmp.py`, `live_proof.py`, `live_cmp.py`)
"Before" = a worktree of `6be27ad047c` (this branch's start, proven equal to master's `d79b65ea1c1` the night before);
"after" = this branch, the final code of the engine path. Same venv.
| What | Runs | Result |
|---|---|---|
| v8 strategies (they read no feed), `core.launcher.run_backtest` as the live proof calls it | 8: 077-01 1d (BTC 2019-25, ETH 2022, DOGE 2021-25), 031-01 1d (BTC 2019-25, XRP 2023), 067-02 1d (LTC 2020-24), 026-04 **1h** (ETH 2022-01..08, BTC 2024-05..08) | `bars.csv`, `trades.json`, `metrics.json`, `portfolio_states.csv`, `forecast_distribution.csv`, `manifest.json` (less `run_id`, `created_utc`, `git_sha`): **48 of 48 identical** |
| a feed-reading strategy (the batched join is on its path): funding + price, Binance AVAXUSDT | 1h 2024-03..06, **4h** 2024-04..12 | **12 of 12 identical** |
| the live portfolio v8_12coins (reads no other coin): `backtest` mode (bars 1h, continuous, w28) and `mock` mode (10 days, a fake Kraken serving the local hourly files) | 180 + 180 instances | every session file (records, candles, account, orders; `session.json` less its commit and times): **414 of 414 identical** |

### (b) The suites, counted before and after (same venv, `-n 4`; a "Timeout (>30 s)" under load rerun alone)
| Suite | Before (`6be27ad047c`) | After (this branch) |
|---|---|---|
| the bot's (`cd trading-bot && VENV -m pytest -q -n 4`) | 1,864 passed, 16 skipped, 3 timeouts (passed alone): **1,867 passed** | 1,868 passed, 16 skipped, 5 timeouts (passed alone), 1 failure fixed (`test_aux_feed_venue`: the family's fetcher refused at construction without a bar and a list; now when read): **1,874 passed** = 1,867 − 22 removed (`test_market_layer` 14, `test_live_market` 8) + 29 new (`test_other_coins` 19, `test_live_other_coins` 8, 2 component specs) |
| the live tests (inside the bot's) | 103 + 8 market | the same 103 + 8 (rewritten) |
| the cards' (`--ignore=…/runs`) | 651 passed, 6 failed (the six pre-existing of the night before), 2 skipped | see below |

### (c) No lookahead
`tests/test_other_coins.py`: cutting the other coins' files after D = 2022-07-01 changes no row before D (1d 2022 and
1h 2022-06-20..07-10) and no decision before D (ETH 2022, every column of `bars.csv` and `portfolio_states.csv` but
the two columns of the pre-existing final-balance defect); a row does not depend on the window's start (1d, 1h); each
column is registered with a window of one bar (the guard).

### (e) Live
`tests/test_live_other_coins.py` (8): a strategy reading only the other coins accepted, funding still refused;
**backtest mode = the engine** (Test 2); **mock fetches only the portfolio's coins** and replays identically; **paper
(simulated clock) asks Kraken only for the portfolio's coins**, gives no row before its bar has ended, replays
identically; a late last hour of the traded coin; another coin without candles gives live the backtest's frame with
the same bars missing.

## Stage 5. The components (the components step's standards)
| Component | Measures | 1d (period 20), 98 % / 80 % of values | 1h (period 24), 98 % / 80 % |
|---|---|---|---|
| `MarketMoveComponent` (rebuilt) | the run's coins' average log move over the period | −0.46..+0.48 / −0.21..+0.25 | −0.11..+0.09 / −0.04..+0.04 |
| `CoinAgainstMarketComponent` (rebuilt) | the coin's move minus the market's | −0.34..+0.53 / −0.15..+0.17 | −0.08..+0.12 / −0.03..+0.03 |
| `CoinRankAmongCoinsComponent` (rebuilt) | the coin's mean rank among the other coins − 0.5 | −0.15..+0.17 / −0.08..+0.09 | −0.13..+0.14 / −0.07..+0.07 |
| `CoinsMovingTogetherComponent` (new) | (coins rising − falling) / counted, averaged | −0.29..+0.35 / −0.16..+0.20 | −0.24..+0.25 / −0.14..+0.15 |
| `CoinBehindLeadersComponent` (new) | the leading third's move − the coin's | −0.40..+0.66 / −0.05..+0.33 | −0.09..+0.13 / −0.01..+0.07 |
(Measured on the 25 portfolio coins as the list, each as the traded coin; 1d 2019-01..2025-10, 45,682 values; 1h
2024-01..06, 101,137 values.) Each: the standard checks passed (warm-up, hand computation from the raw columns at 3
bars × 3 settings, engine, validator); real data passed (every cached Kraken coin as the list; the harness now starts
a family from the bar after which another coin always has a close: before it, BTC and LTC in 2013-15 had one or two
other coins with empty days, an honest no-market); a catalogue row with the spread (191 classes); a classing row; a
build record (`components/builds/<Class>/answer.md`), `INDEX.md` and `journal.jsonl` lines. `data_available.md`'s row
says what a strategy reads.
**The four research questions are testable:** (1) the market's own trend: `MarketMoveComponent`; (2) strong and weak
coins: `CoinRankAmongCoinsComponent`, `CoinAgainstMarketComponent`; (3) how many coins move together:
`CoinsMovingTogetherComponent`; (4) leaders and laggards: `CoinBehindLeadersComponent`.

## Stage 6. The trial (`market_raw_trial_run`, data use 2; 00:48 to 01:20 UTC)
**Purpose and expected outcome (written before):** see every step accept an idea that reads the other coins of its
run's list, end to end, in the research run's form (`--data-use 2`); a few USD. Expected: step 3 plans it with the new
components, steps 4 to 7 run on it.
| Idea | Step 3 | Step 4 | Step 5 | Step 6 | Step 7 | USD |
|---|---|---|---|---|---|---|
| 135-01: in a broad rise, a laggard does better **than the leaders** over 5 days | **untestable**: the outcome is relative (a one-coin book cannot hold it; topic 76 of the night before) | | | | | 1.39 |
| 135-02: in a broad rise, a laggard **rises** over 5 days, more the larger its gap | **plan** (fit adapted): regime `CoinsMovingTogetherComponent` (10) ≥ 0.2; forecast `CoinBehindLeadersComponent` (10), standardised, long only, `signed_power` 2; the supporting check reads the record's other-coin columns | 12 drawn coins (XRP, ALGO, ZEC, CRV, GRT, DOGE, TRX, BCH, DOT, ADA, ATOM, ETH) as the list, 32 windows each less the data use's; every record holds its 11 other coins (55 columns), the manifest names them; 27 min beside the suites | **no effect** (t 0.95, 136 days) | not profitable enough (Sharpe 0.71; holding's 1.17) | 7.c, 7.g ran; 7.a, b, d, e: entry not met | 2.83 |
**Reading: every step accepted the idea that reads the other coins; nothing broke.** The idea itself is not real on
these coins (t 0.95): the research's answer, not the layer's. Two findings: (1) step 3's reason for 135-01 said "the
record holds no other coin's prices": no longer true; `common/backtest_record.md` now names the other coins' columns
(a definition, not a rule change); a relative outcome stays untestable while the book trades one coin (topic 76, for
the operator). (2) Step 3's regime threshold (0.2 on a 10-day breadth) is inside the measure's spread (the catalogue's
1d values: 80 % within −0.16..+0.20 at period 20): the spread in the catalogue did its job.

## The report to "@parent" (01:41 UTC) and the four research runs (launched by the designer, from this branch)
Themes in the operator's words, by `common/idea_category.md`'s definitions; each names only what a strategy reads; each
asks for the coin's own next move (the trial: a relative outcome is untestable while the book trades one coin).
```
python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run n1218_mkttrend_run --python VENV_PYTHON --data-use 2 --budget 20 --theme "The market's own trend read for a coin (macro and other markets): how the other coins of the run's list moved on average over the last days or hours (the trend of their market, its strength, a turn in it) and what follows for one coin's own next move. A strategy reads its coin's bars and the other coins' bars of the run's list, together, never one coin by name; the outcome is the coin's own next move."
python3 ... --run n1218_strongweak_run ... --theme "Strong and weak coins (relative value between assets, compared with other assets at the same time): a coin that has moved ahead of the other coins of the run's list (its place among them, its move against their average) keeps going or falls back over the next bars. Read from the coin's bars and the other coins' bars at the same time, never one coin by name; the outcome is the coin's own next move."
python3 ... --run n1218_together_run ... --theme "How many coins move together (macro and other markets): on a bar or over a few bars, how many of the run's coins rose and how many fell (a broad move against a split one), and what follows for one coin's own next move. Read from the coin's bars and the other coins' bars of the run's list, never one coin by name."
python3 ... --run n1218_leaders_run ... --theme "Leaders and laggards (relative value between assets): the coins of the run's list that have already moved most, and a coin that has not moved yet: does the laggard follow the leaders, or stay behind. Read from the coin's bars and the other coins' bars at the same time, never one coin by name; the outcome is the coin's own next move."
```
(`...` = the first line's `--python VENV_PYTHON --data-use 2 --budget 20`.)

## The feed review's defects on this line (session C's review, `common/extra_series.md` section 4; the designer: "D1
inside the design; D3, D4, D7 after your proofs"), each a separate item
| # | Defect | Fix | Test | What it changes elsewhere (measured) |
|---|---|---|---|---|
| D1 | a per-coin feed with no rows for a coin took another coin's rows | `feed_registry.FEED_SCOPE` (per coin: funding, whale, the other coins; market-wide: Fear and Greed); `register_feed(scope=)`; the engine, the live instance and the replay pass it; a per-coin feed with no rows stays empty (or is refused if required) | `test_feed_review_fixes.py` (3) | nothing that runs today (one coin per run; this layer keys its family by the traded coin). Five test doubles of `register_feed` given the new parameter |
| D3 | `bars.csv` rounded every column to 6 decimals | the run's registered feeds' columns at full precision (`write_bars_csv(full_precision=)`) | 1 | a run reading no feed: the same file; a feed-reading run: only the feed's columns (2 funding runs: only `funding_rate` differs, equal once rounded); the other coins' raw prices keep their digits (PEPE ~1.4e-06 was 0.000001) |
| D4 | the manifest identified the price data only | `manifest.feeds.data`: per registered feed (a family as one) its source and the hash of the rows attached (`run_artifact.feed_data_sha256`) | 1 + the D146 test | a run reading no feed: the same manifest; a feed-reading run: the `data` block added |
| D7 | a per-bar feed (fill `none`) after its last row was repeated in a backtest, empty live | empty in both (`_premerge_aux_feeds`) | 1 | nothing that runs today (funding is `carry_forward` on this line; the other coins' frame has a row at every bar) |
Not taken: session C's strict-xfail tests as they are (their D3 case calls `write_bars_csv` with no feed named, their
D4 case asks `data_sha256` to hash every column: that would change every run's manifest); the same defects are tested
here on the fixed functions. **For the merge with session C's line:** both change `data_manager.py` (this line:
`_asof_lookup*`, `_attach_aux_columns`, `register_feed`, `_premerge_aux_feeds`'s fallback and D7 lines, `__init__`)
and `feed_registry.py` (this line: `FEED_FAMILIES`, `OTHER_COINS`, `FEED_SCOPE`; C: `FEED_FILL['funding_rate']`,
`accrue`).

## Hardening (01:30-01:45 UTC)
| Case | What happens | Where |
|---|---|---|
| a venue with hourly files only (Binance's local files) | **found and fixed:** the other coin was never shown (its first day was read from a daily file only); now the earliest first row of its files | `first_day`, `test_a_venue_with_hourly_files_only...` |
| a coin listed twice | refused (it would count twice in every aggregate) | `others`, `test_a_coin_listed_twice_is_refused` |
| a coin of the list without files | its columns empty | `test_a_coin_of_the_list_without_files_has_no_values` |
| 4h bars | built from the traded coin's file bar; from hourly files the same OHLC, the summed volume equal to 1e-9 | `test_4h_bars_built_from_the_hourly_files...` |
| the traded coin outside its list | every coin of the list is another coin | `test_the_traded_coin_need_not_be_in_the_list...` |
| a list of one coin | no other coin: the market is the coin itself, the rank and the leaders NaN | the same test, the components' tests |
| a strategy reading the other coins, no list given | refused at load (`FeedRequirementError`) | `test_a_strategy_reading_the_other_coins_with_no_list_is_refused` |
| the other coins' files end before the traded coin's | the frame has a row at every bar of the grid: those bars empty, never the last row repeated | `other_coins_frame` |
| early years with one or two other coins with empty days (BTC, LTC 2013-15) | the rank and the leaders NaN on those rows: an honest no-market | the real-data check |

## For the operator's approval: separate items (what the night before's A to E become)
| Item | What | Night before | Proof | Risk | Merging needs |
|---|---|---|---|---|---|
| **A'. The backtest side** (shared code) | the run's list carried (step 4's `protocol`, the common record, `run_protocol.py`, `run_backtest`, `BacktestEngine`); the other coins of the list, raw, as one feed family (`data/other_coins.py`, `OtherCoinsFetcher`, `FEED_FAMILIES`, `OTHER_COINS`); read at the traded coin's file bar; the manifest names each k; the `BAR` declaration kept | replaces A (market.yaml, market.py, MarketFetcher, three feeds: removed) | stage 4 (a), (c), (d); 19 + 4 tests | low: runs only for a strategy declaring `other_coins`; record width grows with the list (120 columns for 24 other coins) | the operator's go |
| **B'. The live side** | the other coins from the portfolio's own candles (no other request); the instance registers the family column by column; the replay rebuilds it from the recorded candles; the live attach computes a pushed grid once per push | replaces B (its 13 extra requests an hour removed) | stage 4 (e): 8 tests; stage 7 below | medium: the live path trades money; inert for a portfolio that reads no other coin (414 of 414 files identical) | the operator's go, then the live steps of stage 7 (no watched paper run: the operator) |
| **C'. The research rules** | C kept (the steps' picture derived from `data_available.md`); the row "macro and other markets" now says what a strategy reads (the other coins of the run's list, together, never by name); `common/run_coins.md` (the definition); `backtest_record.md` (the other coins' columns); `target_box.feed_columns` reads a family | C, reworded | `test_data_text.py`, `test_target_box.py`; the trial: steps 3 to 7 accepted it | low | with A' |
| **D'. The components** | 5: the three rebuilt on the raw columns (`MarketMove`, `CoinAgainstMarket`, `CoinRankAmongCoins`) + `CoinsMovingTogether`, `CoinBehindLeaders`; catalogue rows with measured spreads, classing rows, build records | replaces D | the standard checks, real data, the reproduction of the old values | low; they need A' | with A' |
| **E. The speed changes** of the night before | unchanged | E | | | as the night before |
| **E'. The batched per-bar join** (shared code) | the float feeds of one pre-merged frame joined in one lookup (one join per column before) | new | 50 random cases equal to one join per column (values and refusals); 12 of 12 funding files identical | low | the operator's go; needed by A' (50 s → 7.6 s for a daily year with 24 other coins) |
| **F1. D1** feed scope | `FEED_SCOPE`, `register_feed(scope=)` | new (session C's review) | 3 tests | none today | the operator's go |
| **F2. D3** feeds at full precision in `bars.csv` | | new | 1 test; 2 funding runs: only `funding_rate` differs, equal once rounded | changes the record of feed-reading runs (that column) | the operator's go |
| **F3. D4** `manifest.feeds.data` | per feed: source, hash of the rows attached | new | 1 test + D146's | adds a block to feed-reading runs' manifests | the operator's go |
| **F4. D7** a per-bar feed after its last row empty | | new | 1 test | none today | the operator's go |
| **G. The commit mark once per process** (shared code; the designer's ask, measured by session E) | `reporting/run_artifact.run_git_sha`: `_get_git_sha` read once per process and working directory (`git status` over 1.75 M tracked files: about 5 s per window); `_get_git_sha` unchanged | new; commit `51805165580`, takeable alone | 6 windows (4 daily, 2 hourly) old against new in one tree: 36 of 36 files identical, the mark included; a daily window 6.5 s → 1.2 s after the process's first, an hourly 11.0 → 5.7 s; 2 tests | a tracked file edited during a run: before, the windows ending after it were marked `-dirty`; now every window of the process keeps its first mark. Right for code (loaded at the process's start: the mark names the code that ran); for a tracked data file edited mid-run, the mark was only approximate before (read at the window's end) | the operator's go |
**Not to merge:** the trial's run folders (`market_raw_trial_run`, 2.7 MB) are trial records (their reading is here).
**Merge order with session C's branch:** both change `data_manager.py` and `feed_registry.py` (the functions named above).

## Stage 7. The live steps for a portfolio holding a strategy that reads the other coins (02:00-06:00 UTC)
**The operator:** "we do not need watched paper run - look at live trading steps we did for current bot version
(baxktest on server, mock, etc..) we just need to do the same". **The test portfolio:** `v8_12coins` (15 strategies, 12
coins) + two strategies reading the other coins: the trial's plan 135-02 (1d; breadth regime, gap to the leaders) and
the bot's test fixture `reads_the_other_coins` run on **1h** bars (a daily fixture: it trades almost every hour there).
Weight 0.3333 each, no cap; `live/portfolio.load` accepts it (17 strategies, 204 instances). Nothing on the host.

### The steps, and what each must show
| # | Step (`live_preparation/`) | What it must show for such a portfolio | Run here | Result |
|---|---|---|---|---|
| 1 | `02_backtest_mode.md` **Test 1** (`--bars own --period windows`: each record against the research's common record, byte for byte) | the research reproduced, **provided the common record was made with the same list as the portfolio** (`run_coins.md`: the common record's list is the 25 portfolio coins; a portfolio trading other coins reads another market) | no: the two strategies have no common record (not research results) | for the operator: a portfolio holding such a strategy either trades the common record's coins, or its strategy's common record is made again on the portfolio's coins before Test 1 |
| 2 | `02_backtest_mode.md` **Test 2** (`--bars 1h --period continuous`: each record against the engine on the same hourly files, `portfolio_proof engine`) | P1 every record identical to the engine run with the portfolio's coins as its list | `stage7_market_bt`, w28 (2025-01..04), 204 instances, 51 min | **P1 191 of 204**; the 13 others all on **ZEC**, every daily or 4h strategy (v8's 12 and 135-02): the engine closes one more last bar (121 against 120). **Pre-existing:** the base code on plain v8 gives the same 12 ZEC records (168 of 180). The two strategies reading the other coins: identical on every other coin (135-02 on 11, the 1h one on 12). P2 passed (0.500 of a step). P3: see below |
| 3 | `02_mock_mode.md` / stage 5 (`--mode mock --days 30`: Kraken Futures' own candles fetched once, served hour by hour; `portfolio_proof replay`) | P1 the replay identical on the recorded candles; Kraken asked for the portfolio's coins only; P2; P3 | `stage7_market_mock`, the last 30 days (cutoff 2026-11-18, end 2026-12-18), real Kraken (public candles), 15 min | **P1 204 of 204 identical** (both strategies reading the other coins included); **12 candle files only** (no other coin fetched); each record of such a strategy carries its 11 other coins (55 columns). P2 passed (0.500). **P3 failed:** residual before costs daily max 0.000823 (tolerance 0.0005), cumulative +0.82 % (tolerance 0.5 point); after costs daily max 0.000162, cumulative +0.11 % (shown) |
| 3' | the same mock, **plain v8** (the base line for P3) | | `stage7_v8_mock`, same 30 days | **PASS**: P1 180 of 180, P2 0.495, P3 residual daily max 0.000061, cumulative +0.006 % |
| 4 | `04_hosting.md` / `06_live.md` L4: a 1-day `paper` on the host before any live use | the paper proof's replay identical; the hour's requests = the portfolio's coins | no (nothing on the host tonight) | for the operator, as for any new portfolio |
| 5 | `06_live.md`, live | unchanged | no | |
**Reading:** every decision of a strategy reading the other coins is the engine's, in backtest mode and on Kraken's own
candles (P1), with no coin fetched beyond the portfolio's. Two failures, neither from the layer's decisions: the ZEC
last bar (pre-existing, plain v8 too) and P3 with the two added strategies (plain v8 passes it). P3 is the account's
return against the records' arithmetic before costs: its after-costs gap is small; the before-costs one grows with
the cost the proof adds back per trade, and the 1h fixture trades almost every hour.

### One branch or two (the designer's question, 05:50)
Session C's `night20261218-data-on-market-raw` (head `0f7ca49dd09` at 05:52) carries every commit of this branch
but the last (`f97d28d80c5`: D7's two older tests, which C fixed there with the same hunks) plus C's 69 commits.
**Recommended: the operator approves item by item (the table above), and merges from C's one branch** once C's proofs
at its head pass (the bot's suite counted at its head; the v8 reruns; my items' proofs hold there for my code paths,
but `data_manager.py` and `feed_registry.py` carry both lines: the funding feed's rule changed on C's line, so a
funding-reading run differs there by C's D2/D5, not by mine). Two items can be taken alone from this branch if the
operator wants them before the rest: **G** (commit `51805165580`, the commit mark once per process) and **E'** (the
batched join, inside `a32f3d6902c`, not separable without a cherry-pick of part of a commit: I would take it with A').

### A defect of this branch that reached the market runs (found 06:00 UTC)
The four market runs were launched from this branch after D7 (`c673519fdb5`) and before its two older tests were
fixed (`f97d28d80c5`). The components step's checks run bot tests; one of them failed on D7's change, so every build
in those runs failed whatever the class (the together run's `OtherCoinsFallShareComponent`: "built" three times, each
refused by `test_aux_feed_agg_last_resample`). My error: I did not rerun the whole bot suite after the D items before
saying the branch was proven. Told the designer at once with the remedy (bring `f97d28d80c5` into the runs' branches
through the loop's conductor, then retry the builds). **Known gap, separate:** the leaders run asks for "the leaders'
own move" as a condition; only the gap to the leaders exists in the catalogue.

### P3, isolated (05:50-06:25 UTC, the same 30 days on Kraken's own candles, each run with its replay)
| Portfolio | Trades of the added strategy | P1 | P2 | P3 before costs (residual daily max / cumulative; pass: 0.0005 / 0.5 point) | P3 after costs (shown) | Verdict |
|---|---|---|---|---|---|---|
| plain v8_12coins | | 180 of 180 | 0.495 | 0.000061 / +0.006 % | +0.048 % | **PASS** |
| v8 + 135-02 (1d, reads the other coins) | 0 (its breadth regime never met in these 30 days) | 192 of 192 | 0.495 | 0.000061 / +0.006 % | +0.048 % | PASS (tests nothing of P3 for it) |
| v8 + the 1h fixture rebuilt on the coin's own price (same transforms and sizing) | 2,767 | 192 of 192 | 0.500 | 0.000182 / +0.015 % | +0.125 % | **PASS** |
| v8 + 135-02 + the 1h fixture **reading the other coins** | 3,119 | 204 of 204 | 0.500 | **0.000823 / +0.82 %** | +0.11 % | **FAIL (P3 before costs)** |
**Reading, faithfully:** the decisions are the engine's in every run (P1), so the strategy reads the other coins live as
in the backtest. The account's return after costs matches the records within the shown range in every run. The
before-costs comparison fails only with the hourly strategy reading the other coins; turnover alone does not explain
it (the own-price variant of the same turnover passes). The records' trade columns are present. **Cause not found
tonight.** For the operator: stage 7's mock step is **not passed** for a portfolio holding such an hourly strategy until
P3's before-costs gap is explained (the next check: P3 per coin and day, the account's fills against the records' cost
estimate). The daily strategy reading the other coins passes, but it did not trade in the window.

## Known gaps found by the market runs (for the operator; the designer's asks, 06:00-06:50 UTC)
| # | Gap | Cause (measured) | Where it is | Done tonight |
|---|---|---|---|---|
| K1 | every component build in the four market runs failed (`OtherCoinsFallShareComponent`, together run) | this branch's D7 broke an older bot test the components step runs; the runs were launched before its fix | `f97d28d80c5` | the runs took `f97d28d80c5`; the together run's wish then built on attempt 1 (the designer, 06:50) |
| K2 | the builder answered "cannot build: needs other-coin data" for "three-day return rank among coins" (mkttrend run) | its own prompt hard-coded "computed from the coin's own bars" and "cannot build: another coin"; it was not derived from `data_available.md` as steps 1 and 2 are since the night before; the rework had updated the catalogue only | `components/helper/system_prompt.md`, `build_component.system_prompt` | **fixed** (the prompt renders `{{DATA_PROVIDED}}` and points to the catalogue's Feeds; one rule for every prompt); re-asked the run's two wishes (`n1218_reask_run`): the first now **built** (a setting of `CoinRankAmongCoinsComponent`), its checks below |
| K3 | the leaders run needs "the leaders' own move" as a condition | not in the catalogue (only the gap to the leaders) | the catalogue | no (a wish for the components step) |
| K4 | strongweak run, idea 133-06.b2.b2: every window "warmup_prefetch: strategy not ready after 475 warm-up bars" | **not the family:** its regime detector is in `score` mode, whose readiness needs `lookback` values of each component's history beyond the component's own warm-up; a 475-bar component (`VolatilityMedianAgeComponent`, the agitation) gets 1 value at the cut-off. Reproduced with the agitation component alone, no other coin read: the same assertion | `regime_engine.is_ready` (score mode) against `AdvancedStrategy.stable_bars` (does not add the score lookback) | no (an older limit; for the operator) |

| K5 | the re-ask (`n1218_reask_run`, 1.63 USD): "share of coins up over the period" **built** (`CoinsMovingTogetherComponent`, settings `form`, `horizon`; its default output unchanged, re-checked with the other coins); "three-day return rank among coins" built 3 times and refused 3 times: "the new setting changes nothing on real data" | **this branch's harness gap:** `check_defaults` and `check_new_setting` read real data without the class's feeds (no other coin: both outputs equal); `check_real_data` had the rule, these two did not | `tests/component_harness.py` | **fixed** (the same `real_data(feeds=...)` rule); the wish not asked again (the usage limit) |

### P3: is the before-costs gap the check's own arithmetic from netted orders? (2026-12-20, the operator's quick check; no new run, no code changed)
From the three mocks' files (`live_runs/stage7_*_mock/session_01`: each record's trades and P3's cost per trade, scaled
to the account by `scales.csv`; the account's orders and costs from `coins.csv`, as P3 computes them; scratch
`p3_netting.py`, `p3_split.py`). In % of the account's mean total, over the 30 days:
| Run (P3) | Coin-hours traded | Netted (strategies trading one coin in opposite directions): account − records | Not netted: account − records | Not netted, where both traded: account order / records' trades (median; 95th pct) | Coin-hours with the account's order > 5 % larger: their share of the excess |
|---|---|---|---|---|---|
| v8 + the 1h strategy reading the other coins (**fails**, gap +0.82 %) | 3,351 | 136: **−0.146 %** (the account pays less: netting works as it should) | 3,215: **+0.844 %** | 1.000; **2.38** | **517 coin-hours: +0.846 %**, at every hour of the day (00:00: 48, others 20-30 each) |
| v8 + the own-price 1h strategy of the same turnover (passes) | 2,993 | 141: −0.187 % | 2,852: −0.005 % | 1.000; 1.11 | 203: +0.009 % |
| plain v8 (passes) | 358 | 76: −0.056 % | 282: −0.001 % | | |
Split of the failing run's costs: the account's fees 349.7 against the records' 316.4 USD (+10.5 %), its slippage
436.3 against 396.9 USD (+9.9 %): the account traded about 10 % more notional than the records on the same coin-hours.
**Reading:** netting is **not** the cause (it works the other way). The gap is the account trading **more** than the
records on 517 coin-hours where the records' trades all went one way: the account's order there is up to 2.4 times
the sum of the records' trades, and those coin-hours carry the whole excess. Only with the hourly strategy reading the
other coins (its records are identical to the engine's: P1). **Left, and where to look next:** on those coin-hours,
the account's target (`coins.csv`, `target`) against the sum over strategies of scale × the instance's units after its
decision: whether the account follows a position the record does not hold (for example units read at a bar the
record did not trade), coin by coin and hour.

### P3: why the account traded more than the records (2026-12-20, the operator's go; files only, no code changed)
Scratch `p3_target.py`, `p3_flip.py`, on the same mocks' files.
| Check | Failing run (1h strategy reading the other coins) | Passing run (own-price 1h, same turnover) |
|---|---|---|
| (b) the account's target against the sum over strategies of the day's scale × each instance's units after its decision | equal on all but 12 of 3,303 coin-hours with an order (start and rescale hours) | equal on all but 11 of 2,907 |
| (c) the order against target − position (fill, step rounding) | at most 4.7 USD off (one step) | at most 4.7 USD |
| units moving by more than the record's recorded trade on a traded hour (sum, USD) | 83,447 (388 instance-hours of the hourly strategy) | 8,332 (25) |
| of the hourly strategy's trades where the allocation moved > 1 USD more than the recorded quantity: flips (long ↔ short) | **356 of 403** | 0 of 11 |
| the part not in the recorded quantity | **251,770 of 2,281,494 USD traded (11 %)** | 12 of 1,231,227 USD |
Example (a flip): allocation +2.01 → −0.29: the units moved 4.42, the record's `debug_execute_portfolio_rebalance.quantity`
holds 0.56 (`trade_type` SHORT, the opening leg only).
**Reading: none of (a), (b), (c).** The account is right: its target is the sum of scale × the instances' units, its
order is target − position within a step, and its costs are what it traded. The gap is **the check's own arithmetic**:
on a flip the engine closes and opens, and the record's trade columns keep one leg; P3 adds back the records' cost from
those columns, so it misses the closing leg's cost (about 11 % of the hourly strategy's notional here), while the
records' value does include it (after costs the account and the records agree: +0.11 %). **It does not depend on
reading the other coins:** any strategy that flips between long and short gets it, daily or hourly; the fixture
reading the other coins flips often (sizing up to ±2 and a regime switch), the own-price variant of the same turnover
did not flip, v8's strategies rarely do. **For the operator:** the market layer's live path is not at fault; P3's
cost add-back should take a flip's two legs (the record's allocation change × value / close, not the logged
quantity), a fix to `live/proof/portfolio_proof.py` for its approval; stage 7's mock step then to be read again.
