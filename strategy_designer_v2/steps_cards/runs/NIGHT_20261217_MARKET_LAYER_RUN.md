# Night of 2026-12-17, session 3: a strategy reads other coins and the market (the market layer)

Branch `night20261217-market-layer`, from `d79b65ea1c1`. Plan: `NIGHT_20261217_RUN.md` (session 3). Times in UTC.

## For the operator's review (written 07:20 UTC; the night's detail follows, stage by stage)

### 1. What was built, in one table
| What | Plain words | Proof, with its numbers | What it changes elsewhere |
|---|---|---|---|
| The market layer, backtest | a strategy can read the market's move over each bar, how many coins count, and its coin's place among the coins; "the market" = the average move of the 25 portfolio-group coins (never a final coin), each counting equally from its 91st day | 8 runs of 4 v8 strategies (one hourly) identical with the base commit on every record file; cutting the other coins after a day changes no value and no decision before it; the market at a bar is the same whatever the window's start | nothing for a strategy that reads no market column (no feed registered) |
| The market layer, live | the live run fetches the market's other coins (only when a strategy reads the market), computes the same columns from its candles, gives a bar's row only once the bar has ended | the live run's backtest mode equals the engine (Test 2); mock and paper runs replay identically; no market row before its bar ends; a coin without candles gives live the backtest's value; the v8 live tests unchanged (103 of 103) | a portfolio reading the market makes 13 more Kraken requests an hour (v8's coins); nothing for one that does not |
| Three components | the market's move, the coin against the market, the coin's rank among the coins (the fewest that open the three kinds) | the components step's standard checks; on real data a value on every bar once warm (25 coins, 63,386 daily bars); catalogue rows with measured spreads | step 3's catalogue: 189 classes |
| The research rules, derived | what a strategy can read is a table in `data_available.md`; steps 1 and 2 and the idea definition render the rows of what is provided; "provided" = handed to a strategy | with today's set the prompts say what they say today (word diffs below); the census of 1,474 ideas classed with 0 differences; step 1 on the market theme: refused as it is, a brief with the rule | session 4's rows reach the steps with no other edit; step 1 now refuses any theory resting on what a strategy cannot read (named below) |
| Speed | two parse caches, a file-read cache, the per-bar feed join by lookup | results identical (v8 reruns, 4 feed-reading runs, 400 random cases of the join); the market costs 0.43 s per daily window, about 1 s per hourly window; a funding run 24.2 s → 13.5 s | every backtest a little faster; a process reading the hourly market holds about 141 MB of files |
| Two trials | a hand-written daily idea and an hourly idea (new data use) through steps 3 to 7 | both end to end, 4.11 USD; the hourly plan's threshold sat beyond the measure's spread: the catalogue now gives the spread | |

### 2. For the operator's approval: five items, each approvable apart
| Item | Commits | Files | Proof | Risk | What merging needs |
|---|---|---|---|---|---|
| **A. The backtest side of the market layer** (shared code). **The one shared change: a feed declared on the run's bar (`BAR`) is given the run's bar and a one-bar window in `BacktestEngine.load_data`; with no strategy it is not registered** | `6ab75646b61`, `f8a26bfaa4a`, `04b0c42438d` (and the backtest part of `1fbb3c96168`: `bars_from_rows`, `rows_of`) | `trading-bot/config/market.yaml`, `data/market.py`, `data/fetchers/market_fetcher.py`, `data/fetchers/__init__.py`, `data/feed_registry.py`, `core/backtester.py`; tests `test_market_layer.py` (14), fixture `tests/fixtures/market/`, `component_harness.py` (feed columns in the standard checks); two tests that counted the registry's entries (`test_aux_feed_localstorage_flag.py`, `test_whale_footprint_fetcher.py`) | stage 4 (a) and (c); final suites (section 4) | low: runs only for a strategy that declares a market column. A choice to confirm: equal weights, 25 coins drawn in 2026 (named bias: coins that lived to 2026) | the operator's go; `config/market.yaml` follows the next final draw (`common/test_market_coins.py` fails until it does) |
| **B. The live side** | `1fbb3c96168`, `745bbeba3c3`, `d3ecc5e1fe1` | `data/data_manager.py` (`_feed_on_grid` extracted unchanged, `push_feed_rows`, the live join), `live/instance.py`, `live/portfolio.py`, `live/portfolio_run.py`, `live/portfolio_paper.py`, `live/proof/portfolio_proof.py`; `tests/test_live_market.py` (8); `live_preparation/02_market_data.md`, `02_portfolio_config.md` | the engine, replay and paper proofs on a market strategy; the v8 live tests 103 of 103; an independent review (one defect found and fixed, with a test that fails on the old code) | medium: the live path trades real money; inert for a portfolio that reads no market (tested); not run against real Kraken; the request limit not measured | the operator's go; then a watched paper run with a market strategy before any live use |
| **C. The research rules derived from `data_available.md`** | `b0db0354194` (the market counted as provided; question 3 by rule), `762984d5b46` | `common/data_available.md`, `common/target_box.py`, `common/lib.py`, `01_brief/helper/system_prompt.md` l. 3, `02_ideation/helper/system_prompt.md` l. 5-7, `common/idea_definition.md` l. 8-9, `common/idea_category.py`, `reasoning/information/helper/catalogue.py`; tests `common/test_data_text.py` (4), `common/test_target_box.py` (+1), `common/test_market_coins.py` (1); every line in "The rule change" below | today's set renders to today's meaning (word diffs); census 0 of 1,474 changed; step 1 evidence | low; one change of meaning: step 1's refusal now covers any theory resting on what a strategy cannot read (funding, order book, on-chain, sentiment), not only several coins together | the operator's go; session 4's branch adds its rows after merging |
| **D. The three components** (standing go: components built by the components step's standards) | `b0db0354194`, `7f29c2dff9e` (measured spreads) | `strategies/strategy_components.py` (3 classes and `_market_period`, appended), `tests/built_components/` (3 specs), `03_test_plan/helper/reference/component_catalogue.md` (3 rows, the feeds table), `common/idea_category_components.csv` (3 rows), `components/builds/` (3 records), `components/INDEX.md`, `journal.jsonl` | standard checks; real-data checks (section 1) | low; they need A to run | with A |
| **E. The speed changes** (shared code) | `6ab75646b61` (coverage parse), `311eb021a30` (holdout policy parse), `b21a21d64f1` (the per-bar join), `429a1e73755` (file reads) | `data/coverage.py`, `data/data_manager.py` (`_holdout_bounds`, `_asof_lookup_with_causality_guard`), `data/fetchers/base_fetcher.py`; test `test_aux_feed_attach_lookup.py` | identical results: 8 v8 reruns, 4 feed-reading runs (market 1h, 1d, 4h; funding 1h), 400 random cases of the join (same frames, same refusals); the full suite | low; a file changed during a process is read again (key: modification time and size); memory of the read cache (40 frames at most) | the operator's go; independent of A to D |

### 3. Found elsewhere, for the operator (not patched)
- **`balances.USDT.free` and `postRebalance_balances.USDT.free`** in `bars.csv` and `portfolio_states.csv` hold the
  run's final cash balance on every row (measured on the base commit: one value over the 2,952 rows of a v8 run).
- **The 6 cards' tests failing before and after this branch:** `common/test_pinned.py::test_every_helper_makes_the_check_first_in_its_main_block`,
  `common/test_portfolio_book.py::test_reproduces_the_reference_daily_return`, `::test_reproduces_the_files_worst_fall_at_the_factors`,
  `reasoning/judge/helper/test_judge.py::test_the_frame_sizes_today_as_the_live_file`,
  `reasoning/replay/helper/test_part_sizing.py::test_today_reproduced_and_the_filter_neutral`, `::test_the_book_at_today_s_factors_is_today_s_book`.
- **Topic 76** (`topics/76_reading-the-market-what-is-left.md`): a relative-value idea is scored on the coin's own
  return, market move included (the trial's records: correlation +0.024 with the coin's return, +0.040 with its return
  against the market); a market-neutral test needs step 5 to score such an idea on the coin's return minus the
  market's (option A, recommended), or the book to trade the coin against the market (option B, large).
- **Step 3 set a regime threshold beyond the measure's spread** (the hourly trial: ±0.3 on a measure whose 98 % lies
  within ±0.14): fixed on this side by giving the spread in the catalogue; step 3's own rule not changed.
- **Line 7.b proposed final coins** (LINK, UNI, SOL) in a run without `--data-use 2`.
- **Kraken Futures' request limit** for the candle requests: not measured (13 more an hour with the market).
- The cards' test command stopping at collection on `runs/reasoning_e2e/*_test.py`: fixed by the designer on the
  working branch.

### 4. The final suites on this branch's head
Head `7f29c2dff9e` (bot code; the record's commits after it change no code). Same venv, same commands as stage 4.
| Suite | Before (base `d79b65ea1c1`) | After (head) |
|---|---|---|
| The bot's (`cd trading-bot && VENV -m pytest -q`) | 1,841 passed, 16 skipped (6 timeouts under load, passed alone) | **1,867 passed**, 16 skipped: 1,865 in the run + 2 D-146 fixtures that timed out at 30 s under load (the same two as at the base), 18 of 18 passed alone; = 1,841 + 26 new |
| The live tests (inside the bot's) | 103 passed | the same 103 passed + 8 new (`test_live_market.py`) |
| The cards' (`VENV -m pytest -q strategy_designer_v2/steps_cards --ignore=…/runs`) | 645 passed, 6 failed, 2 skipped | **651 passed** (+6 new), the **same 6 failed** (pre-existing, section 3), 2 skipped |
| The v8 reruns (8 runs, 4 strategies, one hourly; 5 record files each) | | **40 of 40 files identical** with the base commit |

### 5. What I would not merge yet, plainly
- **B, the live side, is not for the host yet:** merge the code if approved (it is inert for a portfolio that reads no
  market column, proven), but do not run a market-reading portfolio live before a watched paper run on the real clock
  and a measure of Kraken's request limit.
- **The two trials' run folders** (`market_trial_run`, `market_trial3_run`: 1,411 files, 12 MB) are trial records, not
  research results; their reading is in this record. I would drop them from the merge (git keeps them) unless the
  operator wants them for the run viewer.
- Everything else (A, C, D, E) I would merge as proven.

---

## The need (re-read at each stage)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

**This session's own need:** a strategy can read other coins and the market as a whole (another coin's bars, the
market's move, the coin's place among the coins), in backtest and live alike, so that the kinds of idea never tried
become testable: "macro and other markets", "relative value between assets", "compared with other assets at the same
time" (`common/idea_category.md`). Why: 1,474 of 1,474 ideas tested read one coin's own past; the run of 2026-12-06 on
the kinds the portfolio lacks stopped at step 1 ("not researchable"); v8 loses mostly on coins moving on their own and
when the market falls, and none of its strategies reads the market.

The operator's words: "If built, it should be a layer correctly designed in the backtest bot itself (! This part is
used everywhere, even in live so ask agent to be careful on implem and keeping standardization, clean and structure we
have in current code)".

**Purpose of the night, outcomes expected before it starts** (the plan's): (a) designed, built, proven (same files
today, live unchanged, no leak), then a research run on the branch; (b) designed, the build larger than a night; (c)
the design shows a blocker.

---

## Stage 1. The picture (measured 2026-12-17 00:10-00:40 UTC)

### How bars reach a strategy in the backtest
| Step | Where | What it does |
|---|---|---|
| 1. One coin's file | `core/backtester.py` `BacktestEngine.load_data` (l. 216) | loads `self.symbols[0]` only, through `DataManager.fetch_historical_data` |
| 2. The read | `data/data_manager.py` `fetch_historical_data` (l. 1221) | `CcxtFetcher` with `remote=False`: the local file `local_data/kraken_<COIN>_<bar>.csv` only; the days must be inside `coverage.yaml` (`data/coverage.py`, `DataNotFetched`); two holdout seal guards (request window, returned rows) |
| 3. The bar of the file | `core/launcher.py` `run_backtest` (l. 870) + `coverage.data_bar` | the largest bar with a file that divides the trading bar; `CandleBuilder` builds the trading bars from it |
| 4. Warm-up | `launcher._warmup_fetch_start` (l. 551), `BacktestEngine.warmup_cutoff_timestamp` | `strategy.stable_bars` bars before `start` are loaded and fed, never traded |
| 5. Bar by bar | `DataManager._process_backtest_tick` (l. 1402) → `CandleBuilder._ingest` (l. 500) | one row at a time; a candle closes when a row of the next period arrives (the last by `flush_final_candle`) |
| 6. To the strategy | `TradingBot._process_symbol_candle_completion` (`core/trading_bot.py` l. 301) → `DataManager.get_data_history(symbol, 1)` (l. 951) → `AdvancedStrategy.update` → `RollingBuffer` → each component's `update(data)` | a component reads only the strategy's buffer: the coin's own bars plus the aux-feed columns |

### The one existing way for other data: auxiliary feeds
- `data/feed_registry.py`: `FEED_REGISTRY` (funding_rate, fear_greed), `RESERVED_FEED_REGISTRY` (6 whale columns), and
  four declarations per feed: `FEED_WINDOW_SECONDS` (how far past its timestamp a value aggregates), `FEED_DELAY_SECONDS`
  (when it becomes known), `FEED_AGG`, `FEED_FILL`. A factory per feed: `(symbols, start, end, data_dir, exchange,
  localStorage)` → a `BaseFetcher`.
- `DataManager.register_feed` (l. 797) → `_premerge_aux_feeds` (l. 968): before replay, each feed is shifted by its
  delay, bucketed on the bar grid (`resample(origin="epoch")`, the same epoch grid as `CandleBuilder._align`), filled
  or not, and joined backward (`merge_asof`) through `_merge_asof_with_causality_guard` (l. 332), which **refuses**
  (`AuxFeedCausalityError`) a value whose declared window ends after the bar it is attached to. `_attach_aux_columns`
  (l. 901) joins it again on each bar (the guard again).
- A component declares what it reads: `SubStrategyComponent.consumes_feeds` (`strategies/strategy_base.py` l. 86) →
  `required_feeds` (`strategy_engine.py` l. 627, `regime_engine.py` l. 110, `main_strategy.py` l. 179) →
  `BacktestEngine.load_data` registers **only** the feeds a component declares (D-146, l. 262-281). A strategy that
  declares none registers none: its run is untouched by the feed code.
- Precedent of a feed built on bars: the whale features (window = their bar), one registry entry per column, one
  fetcher and one cache behind them.

### Live
(`live/`, cards `live_preparation/02_*`; read by a helper, facts with lines.)
- One process, one loop over the S×N instances (`live/portfolio_paper.py`); each hour (`PaperRun._run`, l. 208) it
  fetches every coin's completed hourly candles from Kraken (`live/kraken.py` `fetch_completed_candles`, one call per
  coin, `krakenfutures` OHLCV), one retry after 5 s, **then** feeds the instances (`_feed`).
- Each instance has its own `DataManager(mode="live")` and `CandleBuilder` (`live/instance.py` l. 185-210): the same
  strategy, components and `TradingBot` as the backtest, fed through `DataManager.ingest_completed_rows` (l. 1328).
- **Aux feeds are refused live**: `live/portfolio.py` l. 154-157 ("needs aux feeds … not supported by the portfolio
  run"); `AuxFeedConfig.live_value` is never set; `_aux_feed_poll_loop` is never started. Card
  `02_portfolio_config.md` l. 74 says the same; `02_bot_portfolio.md` l. 234: "no v8 strategy needs one".
- A coin still missing after the retry does not decide that hour (`portfolio_paper.py` l. 172-183, `02_clock.md`
  l. 85); no staleness rule exists for feeds (none run live).
- Warm-up live: 2 × `required_bars` before the cut-off, checked on a copy, refuse to start if not ready
  (`02_warm_up.md`).
- With `workers > 1` each instance runs alone in a worker: it rests on "an instance never reads the account"
  (`portfolio_run.py` l. 181); a market read does not touch the account, but needs the other coins' candles.

### Data on disk (measured)
| Bar | Kraken files | Ends | Example |
|---|---|---|---|
| 1d | 48 | 2026-11-26 | BTC from 2013-10-06, ETH 2015-08-07, DOGE 2019-12-19, PEPE 2023-05-16, TAO 2024-07-01 |
| 1h | 41 | 2026-11-17 23:00 | the same first days; hours without a trade are absent (holes) |
| 4h | 41 | built from the 1h files | |
Coins have different first days and holes; the daily and hourly files end on different days.

### How the research cards describe it
- `common/data_available.md` l. 20-26: "Provided means a strategy can read it … It becomes provided when a strategy
  can read another asset's bars (a capability of the engine, shared code, not built)". Code: `common/target_box.py`
  `available_information` (l. 152-170) maps file columns to information; it deliberately does not add "macro and other
  markets" for holding several coins' files (l. 167-169); `common/test_target_box.py` l. 286-301 pins that.
- `03_test_plan/helper/reference/component_catalogue.md`: 186 classes, one row each (checked by
  `tests/component_harness.py` `check_catalogue`); a section "Feed-based components" and a section "Feeds".
- `common/idea_category_components.csv`: 186 rows; none has information "macro and other markets";
  `common/idea_category.py` l. 126 always writes compared = "the asset's own past".
- The `components` step (`components/card.md`): five rules (one measure; a setting only if it changes the output; graded;
  a value on every bar once warm; no lookahead with a "why this can't leak" docstring); checks in
  `tests/component_harness.py`; specs in `tests/built_components/<Class>.py`; records in `components/builds/<Class>/`.
- **The rules that make such ideas refused today** (research cards, not this session's to change; listed for the
  designer): step 1's prompt `01_brief/helper/system_prompt.md` l. 3 ("Each coin is tested on its own bars only … answer
  `not-researchable`"); `common/idea_definition.md` l. 8-9; step 3 `03_test_plan/card.md` l. 34 ("untestable: another
  coin").
- The final coins (`common/coins.md`, draw of 2026-11-26): XLM, SOL, DASH, UNI, LINK, FET, SHIB. **Never read**: so the
  market cannot contain them.

### Findings of the picture
1. The bot already has one mechanism for "data other than the coin's bars, attached at the bar's close, with a
   declared timing and a refusal of a mistimed value": the aux feeds. A strategy that reads no feed never touches it.
2. Other coins' bars are read by the same file path as the coin's own (`CcxtFetcher`, coverage, seal guards) and built
   into bars by the same `CandleBuilder`: nothing new is needed to read them.
3. What is missing: (i) a feed built from other coins' bars, on the run's own bar (a feed today does not know the
   run's bar: its window is a fixed number of seconds); (ii) the definition of "the market"; (iii) live: aux feeds are
   refused, so the live side is a design plus a later build.

---

## Stage 2. The design (before any code)

### "The market", in plain words first
**The market is the average move of the coins of the portfolio group, each coin counting equally, each coin from its
91st day of trading on Kraken, at the bars where it traded.**
- **Which coins:** the 25 coins of the portfolio group of the draw of 2026-11-26 (`common/coins.md`): BTC, LTC, XRP,
  BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE.
  Written once in the bot's config (`trading-bot/config/market.yaml`); a cards' test checks it equals the portfolio
  group of `common/coins.py`, so it changes with the next draw and never holds a final coin.
- **Which weights:** equal. Why: the files hold no market capitalisation; weights by traded value would need a second
  rule and would let one coin carry the market; equal weights read nothing but each coin's own moves.
- **From which date:** a coin counts from its 91st day after its first bar on Kraken (the 90-day rule of
  `data_use.md`: BCH's bad first day is left out by it); the market exists at a bar when at least one coin counts.
- **Why no coin is chosen with knowledge of the future:** at a bar, whether a coin counts depends only on its first
  bar (in the past) and on whether it has a bar at that time; the weights are fixed. **One bias remains and is named:**
  the list of 25 was drawn in 2026 among coins still traded and liquid in 2026, so the market of 2018 is "the coins
  that lived to 2026", not 2018's whole market (coins that died are absent; their data is not on file). It biases the
  market's level upward in early years; it does not let a bar see a later price.

### What a strategy can read (the columns, one per feed)
| Column | Plain words | At a bar |
|---|---|---|
| `market_return` | the market's move over the bar | the average, over the coins that count at that bar, of log(close / the coin's previous close) |
| `market_coins` | how many coins count at the bar | 0 to 25; the visibility of holes, late feeds, young markets |
| `coin_rank` | the coin's place among the coins over the bar | the share of the market's other coins whose move is below the coin's (a tie counts half): 0 the weakest, 1 the strongest |
A coin's move over a bar is measured from its previous bar's close (after a hole, the move since its last trade).
The traded coin may be one of the 25 or not (a final coin in the final test): `coin_rank` compares it with the other
coins either way. Another coin's own bars (BTC's, say) are the same mechanism with one more column per coin; not built
tonight (the fewest columns that open the three kinds; noted below).

### Options compared
| | A. Market feeds (recommended) | B. Several coins inside the DataManager | C. A market file made by a data tool |
|---|---|---|---|
| What | the market's columns are aux feeds: one fetcher reads the 25 coins' files by the price path, builds their bars with `CandleBuilder`, computes the columns; registered, declared, delayed, guarded like every feed | the DataManager loads the 25 coins as extra symbols, replays them with the traded coin, and a new strategy method returns them | a tool writes `market_<bar>.csv` (and a rank file per coin) into `local_data/`; read as a global feed |
| Gain | one mechanism for all non-own data (the operator's "standardization"); a strategy that reads no market is not touched (D-146: no feed registered); the same causality guard; live reuses the same function | most general (any coin's whole bars) | fastest run |
| Effort | one module, one fetcher, registry entries, one shared change (a feed "on the run's bar"); about a night | the replay loop, the component interface, TradingBot and the live instances change: several nights | small, but a second copy of the data to keep in step, a per-coin rank file, and the tool must run hourly live |
| Risk | low: new code runs only when a component declares the feed | high: the hot path of every strategy | drift between the file and its source; a parallel path beside the feeds |
**Recommended: A**, because it adds no mechanism (it is a feed), leaves every current strategy's path untouched by
construction, keeps the one causality guard, and its computation is one function the live side calls as is.

### The design of A
1. `trading-bot/config/market.yaml`: the coins, the day from which a coin counts (91), the weights (equal).
2. `trading-bot/data/market.py`: the definition and the computation, pure functions of bars: `market_columns(bars,
   coin_bars, ...)` takes the coins' bars on the run's bar grid and returns one row per bar start with the three
   columns. Used by the fetcher in backtest and, later, by the live run on its fetched candles.
3. `trading-bot/data/fetchers/market_fetcher.py`: `MarketFetcher(BaseFetcher)`. Its source is the local files of the
   25 coins and of the traded coin, read through `DataManager.fetch_historical_data` (the same read, coverage check and
   seal guards as the price), at the same file bar (`coverage.data_bar`) and built into the run's bars by the same
   `CandleBuilder`. A coin's days outside its file's coverage are left out (the coin does not count there); the traded
   coin's own days are those of the run (already checked by the price read).
4. `data/feed_registry.py`: three entries (`market_return`, `market_coins`, `coin_rank`), one fetcher behind them, as
   the whale columns; their four declarations: window = **one bar of the run** (a new declared kind, `BAR`, the one
   shared change below), delay 0, agg `last`, fill `none` (a bar with no market value stays empty, never the previous
   bar's).
5. **The one change to shared code:** a feed whose window is declared `BAR` is built on the run's bars: at
   registration (`BacktestEngine.load_data`) its window is the run's bar and its factory receives `bar_seconds`. Every
   other feed is registered exactly as today (same call, same arguments). A future feed computed on the run's bars
   (session 4's series, if it is one) uses the same declaration.
6. Components (stage 5) declare `consumes_feeds = ("market_return",)` etc.: the strategy then needs the feed, the
   engine registers it; a strategy without them is unchanged.

### Time alignment (strict)
- A coin's bar is stamped at its start T and is complete at T + bar. The market row stamped T is built only from the
  coins' bars stamped T and earlier: all closed at or before T + bar, the close of the traded coin's bar T, the
  instant the strategy decides.
- It is attached by the feed path: delay 0, bucket on the epoch grid, backward join, window one bar: the causality
  guard refuses any market row whose bar would end after the traded bar's close.
- **When another coin has no bar at T** (not listed yet, under 91 days, a hole with no trade, its file ends earlier, or
  its days are not in the coverage): it does not count at T; `market_coins` says how many did. When no coin counts,
  the three columns are empty (NaN) at T and a component gives NaN (the bot's `propagate_invalid` rule: never a
  made-up 0). The coin's next bar measures its move from its last close.
- Hourly and daily files ending on different days: each run builds the market from the files of its own bar (as its
  price); after a coin's file ends, it does not count.

### Warm-up
Unchanged in definition: the strategy's `stable_bars` (from its components' `get_required_periods`) bars before the
window. The feed is loaded over the same span as the price (warm-up included), so the warm-up bars carry the market's
columns. The 91-day rule reads each coin's first bar in its whole file (before the bar: no future), so **the market at a
bar is the same whatever the window's start** (tested).

### Live (designed tonight; built when the operator approves the backtest side)
- The live run must fetch, each hour, the completed hourly candles of the market's coins it does not already trade
  (for v8's 12 coins: 13 more calls an hour, the same `fetch_completed_candles`), record them in
  `live_runs/<NAME>/candles/<COIN>.csv` like the traded coins (what a restart, a replay and the mock read), and give an
  instance whose strategy reads a market feed the market rows computed by the same `data/market.py` function on those
  candles (the fetcher's source is the run's candles folder instead of `local_data`).
- A late coin: if a market coin's last hour is still missing after the one retry, it does not count in that hour's
  market (`market_coins` one lower, recorded); the decision is not delayed. The traded coin's own rule is unchanged
  (missing: no decision). Its next candle measures its move from its last close, as in the backtest.
- Warm-up live: the market coins are fetched from the same warm-up day as the traded coins.
- Until built, `live/portfolio.py` keeps refusing a strategy that needs a feed (today's rule): nothing live changes.

### How another series enters (for session 4)
Through the same registry and the same four declarations: a level known at an instant (a funding rate, an index) is a
feed as today (window 0, its delay, `carry_forward`); a series computed on the run's bars (like the market) declares
window `BAR` and receives the run's bar. A series read for several coins reads them through `data/market.py`'s coin
read (the price path). One mechanism.

### Why this can't leak (the note)
A market value at a bar stamped T is computed from the coins' bars stamped at or before T, read from the files by the
price path (the same seal guards); each such bar has closed by T + bar, when the strategy decides on its own bar T.
Whether a coin counts at T depends on its first bar and on its having a bar at T, both known at T; the coins and
their equal weights are fixed in advance and contain no final coin. The value is attached by the feed path, whose guard
refuses a value whose bar would end after the traded bar's close. Tested: cutting the other coins' data after a day D
changes no market value and no decision before D.

### Proofs planned (stage 4)
(a) three v8 strategies (077-01 1d, 031-01 1d, 067-02 1d, 026-04 1h) rerun on fixed coins and windows, before (base
commit, a separate worktree) and after, every record file compared; (b) the bot's and the cards' tests counted before
and after; (c) no-lookahead test (cut other coins after D); (d) live tests and mock unchanged.

---

## Stage 3. The build (commit `6ab75646b61`, 00:33 UTC; stage 5's files after it)

| File | What | New or changed |
|---|---|---|
| `trading-bot/config/market.yaml` | the market's definition: Kraken, USD, the 25 coins, 90 days before a coin counts, equal weights | new |
| `trading-bot/data/market.py` | the definition read (`load_market`), a coin's bars by the price path (`coin_bars`: `DataManager.fetch_historical_data` on the covered days, `CandleBuilder` at the run's bar), the moves (`moves`), the columns (`market_columns`, pure), the run's frame (`market_frame`) | new |
| `trading-bot/data/fetchers/market_fetcher.py` | `MarketFetcher(BaseFetcher)`: the three columns for each traded symbol; computed, never stored; one computation for the three feeds (`_LAST`) | new |
| `trading-bot/data/feed_registry.py` | `BAR` (a feed on the run's bar), `MARKET_FEEDS` and their four declarations (window `BAR`, delay 0, agg last, fill none) | changed: three entries added |
| `trading-bot/core/backtester.py` | `load_data`: a feed declared `BAR` is called with `bar_seconds` and registered with a window of one bar; every other feed as before | changed: 5 lines |
| `trading-bot/data/coverage.py` | `load` parses `coverage.yaml` again only when the file changed (modification time and size); returns a copy | changed (speed: a market run asked for it about 130 times, 0.17 s each) |
| `trading-bot/strategies/strategy_components.py` | `MarketMoveComponent`, `CoinAgainstMarketComponent`, `CoinRankAmongCoinsComponent` (stage 5) | 3 classes added at the end |
| `trading-bot/tests/test_market_layer.py` | 14 tests: the definition by hand, no lookahead (cut after D: values and decisions), window-start invariance (1d, 1h), registration, an untouched strategy, the coins | new |
| `trading-bot/tests/component_harness.py` | a component that reads a feed gets the feed's columns in the standard checks (synthetic values; on real data the market's columns) | changed: one rule for every feed |
| `tests/test_aux_feed_localstorage_flag.py`, `tests/test_whale_footprint_fetcher.py` | they counted the registry's entries (8, then 2 open feeds): now 11 and 5, the market's three named | changed: the counts |

**What a strategy now reads, on the real files** (ETHUSD, daily, 2022, a test strategy reading the coin against the
market and its rank): `bars.csv` carries `market_return` and `coin_rank`; 14 to 21 coins count in the market in
2021-22, 23 in early 2024 (hourly). Market computation: about 2 s per daily run, 5 s per hourly run (4 months).

**Found on the way (not mine, reported, not patched):** in `bars.csv` and `portfolio_states.csv`, the two columns
`balances.USDT.free` and `postRebalance_balances.USDT.free` hold the run's **final** cash balance on every row (the same
value from the first row; measured on ETHUSD 2022: 932.73 on all 365 rows). A file compared row by row up to a date
differs there as soon as the run's end differs. It affects any reader of those two columns (the live proof compares
`portfolio_states.csv` whole runs, so it is not hit there).

---

## Stage 4. The proofs (CLAUDE.md, "Shared code")
"Before" is the base commit `d79b65ea1c1` in a separate worktree; "after" is the branch. Same venv
(`/home/user/venv`, `trading-bot/requirements.txt`).

### (a) Held v8 strategies rerun on fixed inputs: identical
Script `rerun.py` (kept in the session's scratch; the call is `core.launcher.run_backtest(config, coin, start, end,
interval_seconds=bar, warmup_prefetch=True, exchange="kraken", market_type="futures")`, as the live proof calls it).
| Strategy (v8_12coins) | Bar | Coin, window |
|---|---|---|
| 077-01 choppy agitated width graded rebound | 1d | BTC 2019-2025; ETH 2022-01..04; DOGE 2021-05..2025-08 |
| 031-01 volatile down day next day rebound | 1d | BTC 2019-2025; XRP 2023-01..04 |
| 067-02 calm choppy month rise continues | 1d | LTC 2020-2024 |
| 026-04 heavy weekend falls continue | **1h** | ETH 2022-01..08; BTC 2024-05..08 |
**8 runs, 7 files each, compared byte by byte:** `bars.csv`, `trades.json`, `metrics.json`, `portfolio_states.csv`,
`forecast_distribution.csv`: **identical in all 8.** `manifest.json`: differs only in `run_id`, `created_utc` and
`git_sha` (allowed: the run's identity and time). `tradesxl.xlsx`: bytes differ (the zip's timestamps), **every cell
identical** (read with openpyxl, all sheets, all rows). A strategy that reads no market column registers no market
feed (D-146): its run does not touch the new code.

### (b) The test suites, counted before and after
| Suite | Command | Before | After |
|---|---|---|---|
| The bot's | `cd trading-bot && VENV -m pytest -q -n 4` | 1,835 passed, 16 skipped, 3 failed + 3 errors, **all six "Timeout (>30.0s)"** under load; the six alone (`--timeout 600`): passed | 1,855 passed, 16 skipped, 3 failed: two timeouts (passed alone) and one real, `test_no_generic_timedelta_warning` (my `pd.Timedelta` in `data/`): fixed (`datetime.timedelta`), then passed |
| | totals once the timeouts are rerun alone | **1,841 passed** | **1,858 passed** = 1,841 + 17 new (14 in `test_market_layer.py`, 3 component specs) |
| The cards' | `VENV -m pytest -q strategy_designer_v2/steps_cards` (CLAUDE.md's command) | **fails at collection on the base commit**: 2 errors, `runs/reasoning_e2e/d1_test.py` and `premise_test.py` are scripts that read `sys.argv` when imported (9.5 minutes, 0 tests run). Pre-existing, reported | |
| | the same with `--ignore=strategy_designer_v2/steps_cards/runs` | 645 passed, 6 failed, 2 skipped | **647 passed** (645 + 2 new: `test_market_coins.py`, `test_target_box.py::test_the_market_counts_as_provided...`), the **same 6** failed (`test_pinned`, `test_portfolio_book` x2, `test_judge`, `test_part_sizing` x2: pre-existing), 2 skipped |
Two tests changed (they count the registry's entries): `test_aux_feed_localstorage_flag` (8 → 11 entries, the
market's three stubbed like the others), `test_whale_footprint_fetcher::test_the_pre_existing_feeds_are_untouched`
(the open registry now holds the market's three; still no reserved whale column).

### (c) No lookahead
`tests/test_market_layer.py` (real files, Kraken):
- `test_cutting_the_other_coins_after_a_day_changes_no_market_value_before_it`: the other coins' bars cut after
  D = 2022-07-01: every market value before D identical (daily 2022, 181 bars; hourly 2022-06-20..07-10), and after D
  only the traded coin itself counts (the cut is real).
- `test_cutting_the_other_coins_after_a_day_changes_no_decision_before_it`: a strategy reading the coin against the
  market and its rank, ETHUSD 2022, run twice by `run_backtest` (full, cut): every column of `bars.csv` and of
  `portfolio_states.csv` before D identical (the market's columns, the forecast, the allocation, the trades, the
  value), except the two columns of the reported defect (the run's final balance on every row); the forecasts after D
  do differ.
- `test_the_market_at_a_bar_does_not_depend_on_the_windows_start` (1d and 1h): two starts, the same values.
- The causality guard: the market feeds are registered with a window of one bar (`test_load_data_gives_a_bar_feed_the_runs_bar_and_a_one_bar_window`).

### (d) Live
`tests/test_live_portfolio.py` (backtest mode, **mock mode** with a fake Kraken, parallel against hour by hour, paper on
a simulated clock with its no-lookahead check, safety, orders), `test_live_kraken.py`, `test_live_coin_scaling.py`,
`test_live_portfolio_from_research.py`, `test_run_report.py`, `test_aux_feed_delay.py`: **103 passed before, 103
passed after** (none skipped: `portfolios/v8_12coins` and the hourly files are present). No file under `live/` is
changed; `live/portfolio.py` still refuses a strategy that needs a feed (the market's included) until the live side
is built.

---

## Stage 6. The trial: one hand-written idea through `run_idea` (01:06 to 01:26 UTC)
**Purpose and expected outcome (written before):** see every step accept an idea that reads the market, end to end;
a few USD. Expected: step 3 writes a plan with a market component (not "untestable: another coin"), steps 4 to 7 run
on it; what breaks in the layer is fixed, what breaks elsewhere reported.

The idea (and its brief, `133_a-coin-ahead-of-the-market-stays-ahead`, written by hand for the trial): *"When a coin
has risen more than the market (the average daily move of the other large coins) over the last 20 days, it keeps
rising more than the market over the next 5 days, and a coin that has lagged the market keeps lagging."*
```
python3 strategy_designer_v2/steps_cards/orchestration/run_idea/helper/run_idea.py 133-01_coin-ahead-of-the-market-keeps-its-lead.md --run market_trial_run --python /home/user/venv/bin/python --brief 133_a-coin-ahead-of-the-market-stays-ahead.md
```
| Step | What happened | USD | Minutes |
|---|---|---|---|
| 3 | **plan** (fit adapted): `CoinAgainstMarketComponent` period 20 (weight 1), hold 5 days; `aux_feeds: ["market_return"]`; its category: price + macro and other markets / relative value between assets / **other assets at the same time** | 1.32 | 0.5 |
| 4 | backtest on BTC, ETH, LTC, XMR, XRP, ZEC, folds A to D (the old data use: no `--data-use 2`) | 0 | 17.7 (beside two test suites: not a speed measure) |
| 5 | inconclusive: slope t 1.20 (clustered by day), 3,419 cases on 617 days | 0.18 | 0.6 |
| 6 | not profitable enough: Sharpe 0.22, minus holding's −0.33, Calmar 0.05 | 0 | 0.1 |
| 7 | 7.b proposed `133-01.b1_lead-persists-wider-coin-set`; 7.g: no ideas (looked at leads over 3 to 60 days, regimes, coins, years); 7.a, c, d, e not run (their entry conditions) | 0.93 | 2.0 |
**Reading: every step accepted the idea end to end; nothing broke in the layer or elsewhere.** Total 2.42 USD.
The idea itself is not real on these coins (t 1.20); that is the research's answer, not the layer's.

**Two findings for the operator (reported, not patched):**
1. **A relative-value idea is tested as a bet on the coin.** The bot trades one coin; the market's own move stays in
   the coin's returns. "The coin keeps beating the market" is tested as "the coin rises", which mixes the idea with the
   market's direction. A test of the idea itself needs the coin traded against the market (long the coin, short the
   market, or the forecast scored on the coin's return minus the market's). Not built; a topic for the operator.
2. **Line 7.b's next idea names final coins** (LINK, UNI, SOL among 19 instruments) in a run without `--data-use 2`
   (the old data use). A research run on the market should be started with `--data-use 2`.

**Speed (measured after the trial):** the market cost about 2-4 s per daily window, three quarters of it the holdout
guard parsing `campaign_data_policy.yaml` on each of the 25 coins' reads; it now parses it again only when the file
changes (commit `311eb021a30`): **0.43 s per daily window, 3.7 s per hourly window** (4 months plus warm-up).

---

## Stage 7. After the reports: the live side, speed, hardening (01:30 to 02:10 UTC)
The designer's session was told at 01:00 that the live side would be built after the trial unless it said no; it did
not answer; built on the branch, every piece only active for a strategy that reads the market.

### The live side (commit `1fbb3c96168`)
| File | Change |
|---|---|
| `data/market.py` | `bars_from_rows` (the bars from any completed candles, by `CandleBuilder`); `market_frame(..., rows_of=)`: the coins' bars from given candles instead of the files (live), the same computation |
| `data/data_manager.py` | `_feed_on_grid`: the feed transform (delay, bucket, fill) extracted unchanged from `_premerge_aux_feeds`, used by it and by the live attach; `push_feed_rows` (live): a run pushes a feed's rows; `_attach_aux_columns` (live): pushed rows joined by the same transform and causality guard; a bar after the last pushed row of a per-bar feed gets NaN, never an older bar's value |
| `data/fetchers/market_fetcher.py` | `rows_of`: the proof's replay computes the market from a session's recorded candles |
| `live/instance.py` | registers the feeds its strategy reads (in the registry's order, as the engine); `feed(rows, feed_rows)` pushes the market rows first |
| `live/portfolio_run.py` | `reads_market`, `market_coins`, `market_rows`; `Slot.feeds`; `Fed.advance` pushes only rows whose bar has ended by the hour; `Start` computes them from the market coins' candles; mock fetches and records the market's other coins only when a strategy reads the market |
| `live/portfolio_paper.py` | launch and each hour: the market's other coins fetched (same request, same retry) and recorded; each market-reading slot's rows extended with the bars that ended (`_extend_market`) |
| `live/portfolio.py` | a strategy needing only the market's columns is accepted; any other feed still refused |
| `live/proof/portfolio_proof.py` | the replay registers the market feeds from the session's recorded candles |
| `tests/test_live_market.py` | 6 tests (below) |
| `live_preparation/02_market_data.md`, `02_portfolio_config.md` | "The market's coins" (what is fetched more, the late coin rule), the refusal line; marked awaiting the operator's go |

Proofs (`tests/test_live_market.py`, 6 passed): a strategy reading only the market is accepted, funding still refused;
**backtest mode (bars 1h, continuous, w28): every instance's record equals the engine's** (`portfolio_proof engine`,
Test 2); **a mock run fetches and records the 25 market coins and replays identically** (`replay`); a portfolio
reading no market fetches no other coin; **a paper run on a simulated clock gives no market row before its bar has
ended and replays identically** (`paper`); `push_feed_rows`: attached at its bar, NaN for a bar with no row yet, a row
pushed once. The live tests of v8 (103) still pass.

### Speed (all measured; results unchanged)
| Change | Shared file | Before | After | Proof |
|---|---|---|---|---|
| `coverage.yaml` parsed again only when it changed | `data/coverage.py` | ~130 parses per market run, 0.17 s each | 1 | the reruns |
| `campaign_data_policy.yaml` (the holdout guard) the same | `data/data_manager.py` | ~50 parses, 0.07 s each | 1 | the seal-guard tests (71 passed) |
| a local file read again in a process is copied, not parsed | `data/fetchers/base_fetcher.py` | hourly market 3.7 s per window | 1.0 s once read | the data tests |
| the bar-by-bar join of a pre-merged feed: the feed's sorted rows read once, each bar looked up by position | `data/data_manager.py` | 30.6 s of a 54 s hourly run (2 feeds, profiled) | 6.6 s | 400 random cases equal to `merge_asof` (frame and refusal, `test_aux_feed_attach_lookup.py`); 4 real runs byte-identical |
Market cost per window: **daily 0.43 s, hourly about 1 s** once the files are read in the process. A 4-month hourly
run of a market strategy: 17.7 s (a plain hourly strategy: about 11 s). Every strategy that reads a feed (funding,
fear and greed) gains the join's speed-up: the same funding run 24.2 s → 13.5 s.

### Final proofs on the final code (commit `429a1e73755`)
- (a) the 8 v8 reruns: `bars.csv`, `trades.json`, `metrics.json`, `portfolio_states.csv`,
  `forecast_distribution.csv` **identical with the base commit, 8 of 8**.
- the feed-reading runs (market 1h ETH, 1d ETH, 4h BTC; funding 1h AVAXUSDT on Binance): the same five files
  **identical** before and after the speed changes, 4 of 4.
- (b) the bot's suite: **1,865 passed, 16 skipped, 0 failed** (= 1,841 at the base + 24 new: 14 market layer, 3
  component specs, 6 live market, 1 attach lookup); the cards' suite (runs/ left out): 647 passed, the same 6
  pre-existing failures.

### Hardening: edge cases checked
| Case | What happens | Where |
|---|---|---|
| A run on Binance asks for the market | refused at load: "the market is defined on 'kraken'" | `test_a_run_on_another_venue_is_refused` |
| A coin of the market not yet listed, in its first 90 days, or with a hole | does not count at that bar; `market_coins` says how many did | `test_a_coin_counts_from_its_91st_day_only` |
| A coin back after more than 30 days without a trade | no move at its first bar back (it starts again) | `test_a_move_is_measured_over_30_days_at_most` |
| The market has no other coin (2013 to 2015: 0 to 2 coins) | `coin_rank` NaN, the component NaN (never a made-up 0) | real-data check, `CoinRankAmongCoinsComponent` |
| The traded coin is a final coin (the final test) | compared with the 25 market coins; the market never holds it | `test_a_coin_outside_the_market_is_compared_with_all_of_its_coins` |
| 4h bars | built from the 4h files where they exist, else from the hourly (the price's rule) | the 4h speed-proof run |
| A market feed pushed late live | that bar gets NaN, never the previous bar's value | `test_a_pushed_row_is_attached_at_its_bar_and_a_bar_without_one_gets_nan` |
| The window's start | the market at a bar is the same | `test_the_market_at_a_bar_does_not_depend_on_the_windows_start` |

### What the operator must approve (merge to master), and what each touches elsewhere
| # | Change | Touches elsewhere | Risk, proof |
|---|---|---|---|
| 1 | The market layer in the backtest (`config/market.yaml`, `data/market.py`, `MarketFetcher`, 3 feeds, `BAR` windows in `load_data`) | only runs whose components declare a market column; others register no market feed (D-146) | proven: 8 v8 reruns identical; no lookahead tests |
| 2 | The market's definition: 25 portfolio-group coins, equal weights, 91st day, 30-day move limit | every market reading; must follow the next final draw (`common/test_market_coins.py` fails until the list follows) | a choice: equal weights (no capitalisation on file); the named bias: coins that lived to 2026 |
| 3 | Three components and their catalogue, classing, build records | step 3's catalogue (189 classes), the category census (question 3 now "other assets at the same time" for a market component: the rule already written in `idea_category.md`) | standard checks and real-data checks passed |
| 4 | "macro and other markets" derived as provided (`target_box.market_columns`) | the conductor's `kept_kinds`: a variety run may now keep "macro and other markets" and "relative value between assets" | decided: the rule change (item C of the review above) |
| 5 | The live side (accepts the market's columns; fetches the market's coins when needed) | `live/` and two live cards; a v8-like portfolio unchanged (tested) | proven by the engine, replay and paper proofs; **13 more Kraken requests an hour** when used |
| 6 | Step 1's prompt and the idea definition | every brief and idea of later runs | done after the designer's go: item C of the review above |
| 7 | Speed: three parse/read caches, the attach lookup | every backtest (faster); a data tool rewriting a file mid-process is read again (modification time) | results identical (reruns, 400 random cases, the full suite) |

### Topics for the operator (not built)
- **Trading the coin against the market** (the trial's finding 1): a relative-value idea is today tested as a bet on
  the coin. A test of the idea itself scores the forecast on the coin's return minus the market's, or trades a hedge.
- **Another single coin's own bars** (BTC's trend for an altcoin): the same mechanism, one more column per coin (e.g.
  `btc_return`); not built (the fewest columns that open the three kinds came first).
- **Pre-existing defects found:** `balances.USDT.free` holds the run's final balance on every row of `bars.csv` and
  `portfolio_states.csv`; CLAUDE.md's cards test command fails at collection on `runs/reasoning_e2e/*_test.py`.

### Memory of the read cache (measured 02:11)
The 25 hourly files held by the read cache: **141 MB** (40 frames at most, about 230 MB at worst); a backtest process
reading the hourly market peaks at about 300 to 430 MB (4 parallel step-4 processes: about 1.7 GB on this machine of
16 GB). Daily: a few MB. To watch on the operator's machine when several hourly market runs go in parallel.

### Step 1 and the research theme: the evidence for item 6 (02:10, nothing committed)
Step 1's helper called on the research theme (sent to the designer), in a run in `--data-use 2`, with a scratch copy
of its prompt:
| Prompt | Answer | USD |
|---|---|---|
| as it is (`01_brief/helper/system_prompt.md` l. 3) | "not researchable: ... That information needs several coins' bars together, and here each coin is tested on its own bars alone." | 0.50 |
| with the proposed wording (the market as a whole may be read; another single coin's own bars may not) | a brief: "001_coin-gap-to-market-reverts: A coin's move beyond or short of the market's move over a bar is partly given back, as liquidity providers and cross-coin traders absorb coin-only flow." (the 12 research coins written by code, no final coin) | 0.60 |

### An independent review of the whole diff (02:15 to 02:25; a separate agent, given the code, not my conclusions)
| Found | Severity | Fix |
|---|---|---|
| Paper mode, 4h or 1d bars: a candle still missing after the retry froze a market row built from a bar closed early (reproduced: `market_return` 0.0085 instead of 0.0046); for the traded coin's own late candle, `coin_rank` frozen wrong | medium (live only; not lookahead: only past data) | a bar's market row is computed once the instance's own candles reach the bar's end (when it decides it); a late *market* coin counts with its bar as known (live cannot tell it from an hour without a trade), written in `02_market_data.md`; the paper proof's replay shows such a difference. Test `test_a_bar_whose_own_last_hour_is_late_gets_its_market_row_when_that_candle_comes`: fails on the old code, passes (commit `745bbeba3c3`) |
| An engine with no strategy registered the market feeds (computed for nothing; raised on Binance) | low (tests only) | with no strategy, a feed on the run's bar is not registered, as before (commit `04b0c42438d`); the D-146 tests pass (18) |
Checked and found sound by the review: no lookahead in `data/market.py` (row T from bars of T and earlier; the 30-day
read; the 90-day rule; ties and NaN in `coin_rank`); the backtest join (row T to bar T, the guard at equality; no
stale value after the market's last row); the attach lookup equal to `merge_asof` (its own 300 random cases); the
live push (no row before its bar ends, NaN after the last pushed row); the three caches (copies returned, keys by
modification time and size, per process under fork); `load_data` unchanged for feeds declared in seconds; no import
cycle.

---

## The reading (against the outcomes expected before the night)
**Outcome (a): designed, built, proven** (same files today, live unchanged for a portfolio that reads no market, no
leak), and more than planned: the live side is built and proven too, instead of designed only.
| Expected | Measured |
|---|---|
| a layer of the bot, one code path for backtest and live | the market is three auxiliary feeds (the bot's one mechanism for other data), computed by one function (`data/market.py`) from the files in a backtest and from the fetched candles live |
| a strategy that does not read the market unchanged | 8 v8 reruns (4 strategies, one hourly) identical with the base commit on every record file, on the final code; live tests 103 of 103 |
| no lookahead | cutting the other coins after a day changes no value and no decision before it; the market at a bar does not depend on the window's start; the guard checks a one-bar window; an independent review found none |
| the three kinds testable | 3 components; "macro and other markets" now derived as provided; a trial idea went through steps 3 to 7; step 1 still refuses the kinds until its wording changes (item 6, the designer's call; the evidence: today's prompt refuses, the proposed one writes a brief) |
**What the need gains, and what is not known yet:** the layer opens the kinds the portfolio lacks (the market's move,
the coin against the market, the coin among the coins); whether one of them raises the live portfolio's yearly
return at the accepted fall is the research run's question, not answered tonight. The trial's one idea was not real
on its coins (t 1.20), and topic 76 shows why such ideas need scoring against the market.
**The step back:** the one change a practitioner would make next is topic 76's option A: score a relative-value idea
on the coin's return minus the market's (the trial's own records: correlation +0.040 against +0.024 on the coin's
return), before spending on a run of such ideas judged on the wrong target.

---

## The rule change: the steps' picture of the data, derived (the designer's GO, 01:37 UTC; applied 02:50 to 03:05)
**What changed:** the data a strategy reads is no longer written by hand in each prompt. `common/data_available.md`
has one row per information (what a strategy can read, in plain words; what cannot be tested); code renders the
rows of the information **provided** into steps 1 and 2 and into `idea_definition.md`'s rule. Information that
becomes provided (a column handed to a strategy, a feed that holds values) reaches the steps with no other edit;
session 4's branch adds its rows (funding, buying against selling volume...) after merging this one.

**"Provided" now means handed to a strategy** (session 4's finding): the bar columns the engine hands a strategy,
asked from `CandleBuilder` itself (timestamp, open, high, low, close, volume), plus each feed of the bot's registry
that holds a value for the workflow's coins, built as a backtest builds it from the local files
(`target_box.handed_bar_columns`, `feed_columns`). **Today's set does not change**: price, volume, calendar
(`number_of_trades`, `quote_asset_volume`, `close_time` no longer count, but volume and calendar come from the
handed `volume` and `timestamp`). On this branch: price, volume, **macro and other markets**, calendar. Funding and
fear and greed: registered in the bot but no file for the Kraken coins: not provided.

**Rendered with today's set (price, volume, calendar):**
- `{{DATA_PROVIDED}}`: The theory will be researched by testing it on historical bars of crypto coins traded on spot exchanges. At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin it trades; volume: each bar's traded volume of the coin; calendar: the time of each bar: its hour, weekday and date. Each coin is tested on what it reads, one coin at a time, so the theory must be about what one coin's reading shows; it may name several coins, as long as it holds for each of them separately. A strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; another single coin's own bars (one coin leading another, a spread between two coins).
- `{{DATA_RULE}}`: is about one coin at a time: what we would see in what a strategy reads of that coin (price, volume, calendar); never in what it cannot read: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; another single coin's own bars (one coin leading another, a spread between two coins);

**Rendered with this branch's set (price, volume, macro and other markets, calendar):**
- `{{DATA_PROVIDED}}`: The theory will be researched by testing it on historical bars of crypto coins traded on spot exchanges. At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin it trades; volume: each bar's traded volume of the coin; macro and other markets: the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; calendar: the time of each bar: its hour, weekday and date. Each coin is tested on what it reads, one coin at a time, so the theory must be about what one coin's reading shows; it may name several coins, as long as it holds for each of them separately. A strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; another single coin's own bars (one coin leading another, a spread between two coins).
- `{{DATA_RULE}}`: is about one coin at a time: what we would see in what a strategy reads of that coin (price, volume, macro and other markets, calendar); never in what it cannot read: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; another single coin's own bars (one coin leading another, a spread between two coins);

**The rendered prompts against today's** (word diff, base commit `d79b65ea1c1` against this branch; script kept in
the session's scratch): step 1 and step 2, with today's set and with this branch's set:
#### 01_brief/helper/system_prompt.md: today's prompt -> rendered with today's set
- delete: «price and volume» -> «»
- delete: «(open, high, low, close, volume)» -> «»
- replace: «So» -> «At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin»
- replace: «must be about behaviour that can show in prices» -> «trades; volume: each bar's traded volume of the coin; calendar: the time of each bar: its hour, weekday»
- replace: «volumes.» -> «date.»
- replace: «its own bars only, never alongside another coin,» -> «what it reads, one coin at a time,»
- replace: «own prices and volumes do;» -> «reading shows;»
- replace: «relation between» -> «strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; the crypto market as a whole at the same time: its move over each bar (the average move of 25 large»
- replace: «such as one» -> «each counting equally) and the coin's place among those coins; another single coin's own bars (one»
- replace: «cannot be tested.» -> «a spread between two coins).»
- replace: «about how two or more coins move together (one leading another,» -> «resting on what»
- replace: «spread, a relation between them),» -> «strategy cannot read,»

#### 01_brief/helper/system_prompt.md: today's prompt -> rendered with the branch's set
- delete: «price and volume» -> «»
- delete: «(open, high, low, close, volume)» -> «»
- replace: «So» -> «At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin»
- replace: «must be about behaviour that can show in prices» -> «trades; volume: each bar's traded volume of the coin; macro»
- replace: «volumes.» -> «other markets: the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; calendar: the time of each bar: its hour, weekday and date.»
- replace: «its own bars only, never alongside another coin,» -> «what it reads, one coin at a time,»
- replace: «own prices and volumes do;» -> «reading shows;»
- replace: «relation between coins, such as one» -> «strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; another single coin's own bars (one»
- replace: «cannot be tested.» -> «a spread between two coins).»
- replace: «about how two or more coins move together (one leading another,» -> «resting on what»
- replace: «spread, a relation between them),» -> «strategy cannot read,»

#### 02_ideation/helper/system_prompt.md: today's prompt -> rendered with today's set
- insert: «» -> «by testing it»
- delete: «price and volume» -> «»
- delete: «(open, high, low, close, volume)» -> «»
- insert: «» -> «At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin it trades; volume: each bar's traded volume of the coin; calendar: the time of each bar: its hour, weekday and date. Each coin is tested on what it reads, one coin at a time, so the theory must be about what one coin's reading shows; it may name several coins, as long as it holds for each of them separately. A strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; another single coin's own bars (one coin leading another, a spread between two coins).»
- replace: «one» -> «what a strategy reads of that coin (price, volume, calendar); never in what it cannot read: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the»
- replace: «bars. Each coin is tested on» -> «blockchain records; the market's mood: a sentiment index, the news; the crypto market as a whole at the same time:»
- insert: «» -> «move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; another single coin's»
- replace: «only, never alongside another coin, the market or an average of coins;» -> «(one coin leading another, a spread between two coins);»

#### 02_ideation/helper/system_prompt.md: today's prompt -> rendered with the branch's set
- insert: «» -> «by testing it»
- delete: «price and volume» -> «»
- delete: «(open, high, low, close, volume)» -> «»
- insert: «» -> «At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin it trades; volume: each bar's traded volume of the coin; macro and other markets: the crypto market as a whole at the same time: its move over each bar (the average move of 25 large coins, each counting equally) and the coin's place among those coins; calendar: the time of each bar: its hour, weekday and date. Each coin is tested on what it reads, one coin at a time, so the theory must be about what one coin's reading shows; it may name several coins, as long as it holds for each of them separately. A strategy cannot read, so a theory cannot rest on: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the coin's own blockchain records; the market's mood: a sentiment index, the news; another single coin's own bars (one coin leading another, a spread between two coins).»
- replace: «one» -> «what a strategy reads of that coin (price, volume, macro and other markets, calendar); never in what it cannot read: how much of each bar's volume was bought against sold, on the coin; the coin's perpetual future: its funding rate; what the»
- replace: «bars. Each coin is tested on its» -> «blockchain records; the market's mood: a sentiment index, the news; another single coin's»
- replace: «only, never alongside another coin, the market or an average of coins;» -> «(one coin leading another, a spread between two coins);»

**Reading of the diff:** with today's set the rendered text says what today's prompts say (one coin's own price,
volume and time; never another coin, the market or an average of coins), now naming the information. **One change of
meaning, named:** step 1's refusal ("not-researchable") was for "a theory about how two or more coins move together";
it is now "a theory resting on what a strategy cannot read", which also covers a request resting on the funding rate,
the order book, on-chain data or sentiment (today step 1 had no rule for those). Step 2 receives the block twice
(its data sentence and the idea definition's rule), as it received the two hand-written sentences. Step 3 is not
changed: its "untestable: another coin, data not in the coin's own bars or data feeds" stays true (the market's
columns are feeds; the trial passed).

**Tests:** `common/test_data_text.py` (4: today's set reads one coin's bars and never another coin or the market; a
provided information moves from "cannot read" to "reads"; one row per information of the standard; steps 1 and 2 and
the definition rendered with no placeholder left); the affected cards' tests (common, steps 1, 2, 3, 7, the reasoning
catalogue): 123 passed, the 3 pre-existing failures only.

### For the operator's approval: every changed line of the rule change
| File | Line(s) | Change | Why |
|---|---|---|---|
| `common/data_available.md` | new section "What a strategy can read, per information" | 8 rows (the standard's information values) | the one place the rule lives |
| `common/data_available.md` | the column table | rows `market_return`, `market_coins`, `coin_rank` (stage 5) | the market's columns classed |
| `common/target_box.py` | `available_information` | provided = handed columns (`handed_bar_columns`, from `CandleBuilder`) + feeds holding values (`feed_columns`, the bot's registry); unclassed columns still shown | "provided" means handed to a strategy |
| `common/target_box.py` | new `data_text` | renders the rows of the provided information | the derivation |
| `common/lib.py` | `with_common`, new `rendered_text` | `{{DATA_PROVIDED}}`, `{{DATA_RULE}}` rendered; a shared file's own placeholder replaced too | one mechanism for every prompt |
| `01_brief/helper/system_prompt.md` | l. 3 | the data sentences and the multi-coin refusal → `{{DATA_PROVIDED}}` and "a theory resting on what a strategy cannot read" | derived, not hand-written |
| `02_ideation/helper/system_prompt.md` | l. 5-7 | the data sentence → `{{DATA_PROVIDED}}` | the same |
| `common/idea_definition.md` | l. 8-9 | the one-coin rule → `{{DATA_RULE}}` | the same; step 7 gets it through `with_common` too |
| `reasoning/information/helper/catalogue.py` | `other_assets` | "macro and other markets" read from the derived provided set, not from finding a sentence in two files | the sentence it looked for is now rendered |
| `common/test_data_text.py` | new | 4 tests | |

### "Compared with" by rule, and the census unchanged
`common/idea_category.py` (stage 5): question 3 is "other assets at the same time" when a component's classing row
gives the information "macro and other markets" (the rule written in `idea_category.md`: "when a component reads
another asset"), never per idea. **Proof:** the 1,474 ideas of the census (`topics/57_review/b21/ideas.csv`), each
classed by `class_idea` with the base commit's code and classing and with this branch's: **0 differences** (every
field). The trial's ideas are classed "other assets at the same time" (their components read the market).

## Found elsewhere, for the operator (not patched)
- `bars.csv` and `portfolio_states.csv`: `balances.USDT.free` and `postRebalance_balances.USDT.free` hold the run's
  final cash balance on every row (measured on the base commit too: one value over the 2,952 rows of a v8 run).
- The cards' tests failing before and after this branch, the same 6 (`--ignore=runs`): `common/test_pinned.py::
  test_every_helper_makes_the_check_first_in_its_main_block`, `common/test_portfolio_book.py::
  test_reproduces_the_reference_daily_return`, `::test_reproduces_the_files_worst_fall_at_the_factors`,
  `reasoning/judge/helper/test_judge.py::test_the_frame_sizes_today_as_the_live_file`,
  `reasoning/replay/helper/test_part_sizing.py::test_today_reproduced_and_the_filter_neutral`,
  `::test_the_book_at_today_s_factors_is_today_s_book`.
- The cards' test command stopping at collection on `runs/reasoning_e2e/*_test.py`: fixed by the designer on the
  working branch (renamed); not touched here.

### Live: a market coin with no candle, and the extra calls (the designer's asks)
- **A market coin with no candle at a bar** (a late feed, a delisting): live builds the market from the candles it
  fetched, the backtest from the files; `test_a_market_coin_without_candles_gives_live_the_backtest_s_value_for_a_missing_coin`:
  DOGE without its candle on 2023-03-10 and from 2023-03-20 on: live's rows equal the backtest's with the same bars
  missing, every value; those days the market counts one coin fewer.
- **The extra calls:** for v8's 12 coins (all in the market) 13 more requests an hour, 25 in all plus at most one
  retry each, made one after the other before the orders. Kraken Futures' limit for these public candle requests:
  **I do not know it; not measured** (the live card already lists "25 requests an hour, far below them: to measure").
  Cost per cycle: about 13 more sequential calls (each a fraction of a second when answered; a retry waits 5 s).

## The second trial: an hourly idea in the new data use (`market_trial3_run`, 02:07 to 03:15 UTC)
Purpose (written before): see the hourly path and `--data-use 2` (the research run's form) accept a market idea end
to end. The idea (by hand): *"When a coin's average place among the market's coins over the last 24 hours is near the
top, it keeps doing better than the market over the next 6 hours."* (`bar: 1h`; a first attempt without the bar line
defaulted to 1d and was refused by step 3 as a 6-hour horizon on daily bars: my error; its files removed.)
| Step | What happened | USD |
|---|---|---|
| 3 | plan (fit exact): `CoinRankAmongCoinsComponent` period 24 in the regime rule (trending when ≥ 0.3 or ≤ −0.3) and as the forecast, `CoinAgainstMarketComponent` period 6 at weight 0; category: other assets at the same time, within a day | 0.21 |
| 4 | 12 research coins (data use 2: LTC, ETH, XMR, INJ, FIL, DOGE, ATOM, LDO, BTC, XRP, AAVE, TRX; no final coin), 32 windows; 35 minutes (beside the suites; a first run stopped by this session's 30-minute background limit and restarted) | 0 |
| 5 | **not observable: 1 case** | 0.20 |
| 6 | not profitable enough (Sharpe −0.28) | 0 |
| 7 | 7.a and 7.g ran (7.b to 7.e: entry conditions not met) | 1.29 |
**Reading:** the layer delivered its columns (`coin_rank` on 99.95 % of 762,246 hourly bars, `market_return` on all).
The plan's regime threshold (±0.3 on the 24-hour average rank) was beyond the measure's real spread (98 % of values
between −0.125 and +0.139): the regime was on for 3 bars. **Fixed where the fault is:** the catalogue rows of the three
components gave only their theoretical range; they now give the measured spread on daily and hourly bars (from the two
trials' records and 8 coins 2018-2025), so step 3 can set a threshold the measure reaches. Not fixed: step 3's choice
itself (its card's rules are not this session's). Total of both trials: 4.11 USD (plus step 1's two evidence calls,
1.10 USD).
