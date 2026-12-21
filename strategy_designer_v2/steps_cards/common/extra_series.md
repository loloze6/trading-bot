# Extra series: how the bot takes a series that is not its coin's own bars (review, 2026-12-18)

A shared mechanism of the bot, reviewed as a whole before more data is added (session C of the night of 2026-12-18,
the operator's plan point a). Its checks: `runs/night_20261218/data_mechanism/` (`mechanism_checks.py` and its
`.json`, `speed_memory.py`); its tests: `trading-bot/tests/test_extra_series_review.py`. The live path is in
"Live" below. The list of series is `data_map.md`.

## 1. Business objective, one question
Can a strategy read a new kind of data and be sure that what it reads at a bar, in a backtest and live, is what was
known at that bar's close, combined the way the series means, and recorded so a result can be audited?

## 2. What "a strategy reads an extra series" means (the business definition)
A **series** is a list of values in time that is not the traded coin's own bars: the funding rate of its perpetual,
the market's Fear and Greed, the S&P 500, the coin's trade count. Each value has a **stamp** (the time the source
gives it) and a **known-at time** (when a trader could first have it: the stamp, plus the period it sums when it is a
count over a period, plus the source's publication delay).

A strategy decides at each bar's close. **It reads a series** when, at that close, every component receives one value
of the series for that bar (and for the bars before it), and that value:
1. uses only values known at or before the bar's close (no lookahead);
2. combines the values that fall inside the bar the way the series means: a **level** (a price, an index) keeps its
   last value; a **count over a period** (volumes, trades) adds the periods; a **rate that accrues** (funding) adds
   what was paid over the bar;
3. says "no value" when there is none (empty), never a made-up one; a level is kept until a new value comes;
4. is the same in a backtest and live, from the same rows;
5. is written in the run's record, at the precision the strategy read it, and the data read is identified.

In the bot a series is a **feed**: a fetcher (it reads the series' file), four declarations per feed in
`trading-bot/data/feed_registry.py` (window, agg, fill, delay) and one transform in
`trading-bot/data/data_manager.py` (`_feed_on_grid`, then the as-of join with the causality guard).

## 3. The elements, one table
Counts from `mechanism_checks.json` (BTC, the real local files, the engine's own registration and join) unless said.
"Right" means it does what the definition above says; "standard" means a practitioner would build it so.

| Element | What the bot does today (file, function) | Right? Standard? | The test that shows it | Defect, proposed fix |
|---|---|---|---|---|
| **A series faster than the bar** (hourly funding on 4-hour or daily bars) | `_feed_on_grid`: the rows are cut into buckets of the bar on the epoch grid (the same grid as the candles), one value per bucket by the feed's `agg`; funding uses `accrue_on_grid` (each rate weighted by the hours it was in force in the bar) | right, standard (a resample to the bar, aligned on one grid) | funding on 1h, 4h built from 1h rows, 1d, 2026-01 to 06 (Kraken's own rows): **4,341 of 4,344, 1,083 of 1,086, 178 of 181** bars equal the sum of the file's rows inside the bar; the 3 others are the 3 hours missing in Kraken's file (the previous rate is held in force: the rule) | none |
| **A series slower than the bar** (a daily value on hourly bars) | a **level** (window 0: S&P 500, VIX, DVOL, Fear and Greed) is attached to every bar after its known-at time and carried; a **count over a day** (window 1 day: the perpetual's volumes, liquidations, open interest, Binance's taker volumes) is read from the first bar closing at or after its stamp + window + delay (`_coarser_on_grid`, built 2026-12-20: D6, 4b; before, it was **refused** on bars shorter than a day, `AuxFeedCausalityError`) | the level: right; the count: right since D6 (before, safe but not standard: refused instead of read when known) | S&P 500 on 1h, 2024-01 to 03: **61 of 61** closes first read at the close of the bar that holds their stamp (1 hour after the 23:00 stamp); `perp_buy_volume` on 1h: refused before D6 (`tests/test_coarser_series.py` since) | **D6** (built 2026-12-20, 4b): stamp every row at its known-at time (stamp + window + delay) and join on that, so a day's volume is read by every hourly bar of the next day. Opens the daily derivatives and flow series to the 4 of 15 v8 strategies on 1h and 4h bars. Daily bars unchanged |
| **An irregular series** (US trading days) | resampled to the bar; empty buckets filled per `fill` (`carry_forward` for a level) | right, standard | S&P 500 on 1d, 2024: **364 of 364** bars equal the last close stamped before the bar's close; **112** bars (weekends, holidays) carry an older close | none |
| **How values inside a bar are combined**, declared per series | `FEED_AGG` per feed: `accrue` funding; `sum` the perpetual's and Binance's volumes, liquidations; `last` open interest, Fear and Greed, S&P 500, VIX, DVOL, the other coins (`other_coins`), the lending rate, the yields, `wiki_views`, the trade count (one row per bar); `mean` exists, used by none | right: each series' kind matches its rule; declared per series (deny by default: a feed missing a declaration is a `KeyError`) | `test_extra_series_review.py::test_every_feed_declares_its_four_rules` (all feeds of both registries) | none |
| **When a value becomes known**: its stamp, its delay, and the guard | each fetcher stamps its rows (funding: the hour it applies from; S&P/VIX: 23:00 of the day FRED publishes; DVOL: the day's end; counts: the day's start with a 1-day window); `FEED_DELAY_SECONDS` shifts a row (Fear and Greed: 1 day); the guard refuses a row whose declared window ends after the bar's close | right; the guard trusts each feed's declaration (it cannot see a wrong stamp) | **new, for every series read from outside** (11 feeds): cutting the file at a day D changes no value on a daily bar closing at or before D (`test_cutting_a_feeds_file_changes_no_earlier_bar`: **10 of 11** passed, funding failed: D5; **11 of 11** since its fix); Fear and Greed: **59 of 59** daily and **1,410 of 1,410** hourly bars read the previous day's value | **D5**: funding fails the cut test on one bar: a rate row is in force "until the next row", so the last 8-hour row of the Binance stand-in counts 1 hour when the next row is not there yet (the value of a bar at the file's edge depends on a row stamped at its close). Fix: a row is in force from its stamp for its source's own period (Kraken 1 h, the stand-in 8 h), until the next row if that comes earlier. Live reads Kraken's hourly rows, where the two rules agree |
| **A missing value** (fill or empty) and what a component then gives | `FEED_FILL`: `carry_forward` for a level (no age limit, operator 2026-09-30), `none` for a count; a component given an empty value returns NaN; the bot then **holds** its position on that bar (`core/trading_bot.py`, CUL-274, operator 2026-10-01) and counts it (`metrics.json` `nan_forecast`); a window outside a file's coverage is not run (`DataNotFetched`) | right for levels and counts; one empty component makes the whole forecast empty (no rule "skip a missing component"): a choice, standard enough | a funding config with one empty bar: that bar's forecast NaN, the next bars back (a check by hand on `ConfigDrivenStrategyEngine`); 0 days missing in the perpetual's 41 files; Binance's XMR flow past its coverage: refused | **D2** (fixed 2026-12-18, `accrue_on_grid`): a rate that accrues, past its file's last row, carried the last bar's **sum** (`accrue` then `carry_forward`): on a real file cut after 2026-03-10, **10 of 10** later days carry 2026-03-10's funding. No backtest reaches it today (every funding file's coverage ends at its last row: 0 of 48 files past it), but live a late fetch would. Fix: past the rule of D5, empty. **D7** (small; fixed by session B: empty in both modes): a count feed (`fill` none) repeated its last row after the file's end in a backtest but was empty live (`_attach_aux_columns`); masked in a backtest by the coverage; one rule for both |
| **Which bar a value belongs to** (the order inside a bar) | a bar [T, T + bar) reads the bucket of the rows stamped inside it (all known by its close); a row stamped at the close goes to the next bar | right, standard (the decision at the close uses everything up to it, nothing at or after it) | funding on 1h: **167 of 168** bars read the row stamped at their start (in force during the bar), **0** the row stamped at their close (the 168th: a missing hour, the previous rate); trade count on 1d: **31 of 31** bars read their own day's count | none |
| **One coin's series, never another coin's** | until D1's fix (merged 2026-12-18: each feed declares its scope, `FEED_SCOPE`), `_premerge_aux_feeds`: when a feed had no rows for the coin, it took the **first coin's rows** of the fetcher (meant for a market-wide feed such as Fear and Greed, stored under its own name) | **wrong** for a per-coin feed | a two-coin DataManager whose fetcher has rows for coin A only: coin B's bars get **A's 5 values** (`test_a_coin_without_rows_never_gets_another_coins_rows`, xfail until the fix; it passes unmarked since) | **D1** (fixed): until 2026-12-18 every backtest ran one coin, so no result was touched (a backtest now holds the run's other coins); it matters as soon as a DataManager holds several coins (session B's rework). Fix: each feed declares whether it is market-wide (one series for every coin) or per coin; only a market-wide feed reads its own name; a per-coin feed with no rows is empty (or refused when required) |
| **Warm-up** | the feeds are read from the run's fetch start (the warm-up included: `launcher.run_backtest`, `warmup_prefetch`); a component's warm-up is its `get_required_periods`, counted in the strategy's `stable_bars` | right, standard | the funding config, BTC 1d, 2023-01: its first traded bar already has its 7-day mean (warm-up rows read); **114 of 114** recorded component values equal -mean(7 bars of the funding read) x 10,000 | none |
| **A window before a series' first value** | the file's coverage (`coverage.yaml`) must hold the whole span, warm-up included; otherwise the window is not run ("the dates were not fetched") | right (no window is run half-blind), standard | night of 2026-12-17: BTC, ETH 17 of 24 windows run with funding, the 7 before 2020 not run (step 4 end to end) | none (a series' history decides which windows a strategy on it can use: `data_map.md`) |
| **What the record keeps** (can a result be audited?) | `bars.csv`: every registered feed's column at each bar (the value the components received) and each component's value (`debug_info.components.<id>.last_history_value`); `manifest.json` `feeds`: registered, dropped, required; `data_sha256`: the prices only | partly: the value is there, but **rounded**, and the data read is not identified | funding config 1h, BTC, 2023-01: **136 of 2,880** funding values in `bars.csv` rounded to 0, **472** off by more than 10 %, median error 4 %; on 1d 0.25 % (`test_the_record_keeps_a_feeds_value`, `test_the_manifest_tells_two_feed_files_apart`, both xfail until D3, D4's fix; they pass unmarked since). `backtest_record.md` does not name the feed columns | **D3** (fixed by session B, `write_bars_csv(full_precision=...)`): `write_bars_csv` rounded every column to 6 decimals; fix: keep full precision for feed and component columns (or round to significant digits). **D4** (fixed by session B, `feed_data_sha256` in the manifest's `feeds`): the manifest identified the price data only; fix: per feed, its file, the hash of the rows read and the coverage's sources over the run (the funding cost already writes the sources). Then `backtest_record.md` names the feed columns |
| **Speed and memory** | one join per feed per bar, over the history the strategy asks for (`_attach_aux_columns`) | acceptable | 018-05 (1h, BTC, 2023-01 window): **12.1 s** with no feed, **14.9 s** with one (+23 %), **20.7 s** with three (+71 %); peak memory 996 MB in all three. Data path alone, 17,531 hourly bars: 3.6 s, 13.9 s (1 feed), 56.6 s (6 feeds) | not a defect; a later gain: attach a feed's column to the candle once, not at each bar |

## 4. The defects, in order of what they risk
| # | Defect | Risk today | Fix | Where |
|---|---|---|---|---|
| D1 | a per-coin feed with no rows for a coin takes another coin's rows | none today (one coin per backtest); a wrong value, silently, once a run holds several coins | each feed declares market-wide or per coin | `data_manager.py` `_premerge_aux_feeds`, `feed_registry.py`; **fixed by session B (merged 2026-12-18)** |
| D3 | the record rounds feed values to 6 decimals | a funding result on hourly bars cannot be audited from `bars.csv` | full precision for feed and component columns | `reporting/run_artifact.py` `write_bars_csv`; **fixed by session B (merged 2026-12-18)** |
| D4 | the manifest does not identify the feed data read | two runs on different feed files (the operator's Kraken export replacing the stand-in) look the same | per feed: file, rows' hash, sources | `reporting/run_artifact.py`, `core/backtester.py`; **fixed by session B (merged 2026-12-18)** |
| D2, D5 | a rate row's span: "until the next row"; past the last row, the last bar's sum is carried | none in a backtest today (coverage); live, a late fetch carries a wrong sum; the stand-in's last row before a cut counts 1 h, not 8 | a row is in force for its own period (until the next row if earlier); past it, empty | **fixed on this branch (2026-12-18, the designer's assignment)**: `accrue_on_grid`, `FEED_FILL['funding_rate']` 'none'; proof in the run record |
| D6 | a daily count is refused on hourly bars | the daily derivatives and flow series cannot reach the 1h and 4h strategies | a row read from its publication (stamp + window + delay), kept until the next: **built 2026-12-20** (4b) | `_feed_on_grid` (`_coarser_on_grid`); `tests/test_coarser_series.py` |
| D7 | a count feed after its last row: repeated in a backtest, empty live | masked by the coverage | one rule (empty) | `_attach_aux_columns`; **fixed by session B (merged 2026-12-18)** |
Each defect was pinned by a strict xfail in `test_extra_series_review.py` (D6, D7: written in the fix's own test); D2
and D5 are fixed here and their tests pass. D1, D3, D4, D7: session B's line (the designer, 2026-12-18 00:00), fixed and merged 2026-12-18: no xfail mark remains
(D7 tested in `tests/test_feed_review_fixes.py`); D6: designed below (4b), for B, built 2026-12-20.

## 4b. D6, designed (the designer, 2026-12-18 00:00: "yours to DESIGN in full in the card tonight ... not to build")
**The need.** A series summed over a day (the perpetual's takers' volume, liquidations, Binance's taker volume; open
interest at the day's end) is refused on hourly and 4-hour bars: the causality guard sees a row whose window (one day)
ends after an hour's close and refuses the whole feed. Yet the day's value is known at the day's end, and every hour of
the next day could read it as "the last completed day". 4 of v8's 15 strategies trade 1h or 4h bars.

**How the bot stamps today (two conventions).** A row carries a stamp; `FEED_WINDOW_SECONDS` says how far past the
stamp its value aggregates; `FEED_DELAY_SECONDS` shifts it. The bucket rule then puts each row into the bar that
contains its (shifted) stamp, and the guard refuses a row whose window ends after that bar's close. So a count's row is
known at stamp + window (inclusive: the daily bar closing at the day's end reads it, as a bar reads its own candle), a
level's row at its stamp (exclusive: a level stamped exactly at a close goes to the next bar: DVOL, Fear and Greed).

| Option | What it is | Daily bars | Other bars | Effort, risk |
|---|---|---|---|---|
| **1 (recommended)** | Keep the bucket rule wherever a row's window fits in the bar (window <= bar: today's path, unchanged). Where it does not (bar < window), stop refusing: the row is read from the first bar that **ends at or after its known-at time** (stamp + window + delay), and stays the bar's value until the next row is known (a count's row past its next period: empty, by its `fill`). The bar reads "the last completed day". | **nothing changes** (the path is not taken) | a daily series becomes readable on 1h and 4h bars; nothing that runs today changes (those feeds were refused there) | small (one branch in `_feed_on_grid`, its test); low |
| 2 | One known-at stamp for every row of every feed (stamp + window + delay) and one as-of join, with one boundary convention for all (inclusive, as candles) | levels stamped exactly at a close (DVOL at the day's end, Fear and Greed at 00:00 + its day) are read **one bar earlier**: results change for strategies reading them | as option 1 | medium; changes existing results: the operator's go, a rerun |
| 3 | A second feed per daily series for short bars ("yesterday's volume") | nothing | readable | small, but a special case per series (against "rules, not patches"): rejected |

**What a component then needs (option 1).** On hourly bars a daily value repeats on 24 bars, so a component's `period`
counted in bars would mean hours of one day. The attach adds, beside the column, the row's own stamp
(`<feed>_stamp`), and a component of a daily series counts its periods in distinct stamps (days), not bars: the same
setting means the same days on every bar size. Components today: `PerpBuyShareComponent`, `LiquidationShareComponent`,
`OpenInterestChangeComponent`, `TakerBuyShareComponent`.

**Its proofs.** (i) Every daily-bar case identical (the 4 v8 strategies x 2 windows, and a strategy on each daily
series: same files). (ii) On hourly bars, the first bar reading day D's row is the hour closing at D + 1 day 00:00
(+ its delay), on real files, every day of a year. (iii) The cut test (`test_extra_series_review.py`) on hourly bars
for every daily series. (iv) Live: the analytics' closed daily bucket appears after 00:00 UTC (measured last night: a
closed bucket unchanged across snapshots); the hourly cycle fetches it at step 1 like a candle.
**Who builds it:** session B's line (the feed mechanism is reworked there tonight); the designer passes this design.
**Built (2026-12-20, branch `c1220-mechanism`, the operator's "ok" with his caution "some aux data timeframe could be
different from hourly or daily"):** option 1, for any period against any shorter bar (a week on daily bars as a day on
hourly bars). A row is published at its stamp + its window (the period it covers) + its declared delay; it is read
from the first bar that closes at or after that time and kept until the next row (a count: at most one period; a
level: until a new row). `DataManager._feed_on_grid` (`_coarser_on_grid`), the one transform of a backtest and of a
live run's pushed rows. Not built: the components' periods counted in the series' own rows (`<feed>_stamp` above):
the four components of daily series still count bars and stay daily-only. Proof: `runs/C1220_MECHANISM_RUN.md`.

## 5. Live: how the live bot takes a series (the design, stage b; part built: each feed's scope, item (1) below, and the push path for the other coins)
**Today** (`live/portfolio.py`, `live/instance.py`, `live/portfolio_run.py`): an instance registers every feed its
strategy reads with the backtest's four declarations, and `DataManager.push_feed_rows` + `_attach_aux_columns` attach
pushed rows through the same transform (`_feed_on_grid`) and causality guard as the backtest. Only the other coins
(`other_coins`) are pushed (computed from the candles the run already holds); `live/portfolio.py` refuses a strategy that
reads any other feed. So the attach is shared and proven for the other coins; what is missing for a series fetched from
outside is **where its rows come from** in each mode, and their record.

**One path for every series** (the rule): the rows a live instance receives are the rows the series' own **fetcher**
returns (`BaseFetcher._fetch_remote`, the function the data tool already uses to write the backtest's file), so the
format, the stamps and the units are those the backtest read, by construction. Per series, two declarations beside
the four of `feed_registry.py`: **its cadence** (when a new row can exist: its known-at time) and **its scope**
(per coin or market-wide, D1). Then, in every mode:

| Moment | What happens | Mode |
|---|---|---|
| launch (warm-up) | rows from the run's warm-up start: the stored file in `local_data/` (the same rows the backtest read), then the source's own API from the file's last row to now | all but `backtest` (its rows are the files) |
| each hourly cycle, step 1 (`02_clock.md`), after the candles | for each series whose cadence says a new row may exist: one call per coin (per series for a market-wide one) for the rows since the last one received; **one retry** a few seconds later if the row expected is not there | `paper`, `live` |
| step 2, before an instance decides | the rows **stamped before the bar's close** are pushed (`push_feed_rows`); the bar's value is made by `_feed_on_grid` exactly as in the backtest | all |
| a row late or missing after the retry | the bar decides without it, by the backtest's own rule for a missing value (a level: the last value; a rate: in force for its own period, then empty, D2/D5; a count: empty); an empty value makes the forecast empty and the instance holds (`core/trading_bot.py`, CUL-274); the next cycle fetches everything since the last row received, so nothing is skipped afterwards | `paper`, `live` |
| records | every row received, warm-up included, in `session_NN/feeds/<file name of the data tool>` (the same name and columns as `local_data/`, with a `received_utc` column) and a `coverage.yaml` for that folder; each instance's `record.csv` (the engine's `portfolio_states.csv`) already carries the series' value at each bar, at full precision | all but `backtest` |
| restart | a new session (each start is flat, `02_stop_restart.md`): the warm-up is fetched again by the same rule | all |
| replay (P1 of `02_mock_mode.md`, `live/proof/portfolio_proof.py`) | the backtest engine reads the session's recorded rows as its feed file (the fetcher's data folder set to `session_NN/feeds/`): the instance's record and the engine's must be byte-identical | `mock`, `paper` |
| `mock` | the rows fetched once at the start through the same fetcher (from the warm-up start to the period's end), served hour by hour: a row pushed only once its known-at time has passed on the simulated clock | `mock` |

**Funding first, in full** (Kraken Futures, `PF_<COIN>USD`; public, no key; measured in section (d) of the record):
- **The source:** `historicalfundingrates?symbol=PF_<COIN>USD` (one call per coin; the whole rolling year, about
  8,770 rows) or `tickers` (one call for every coin: `relativeFundingRate` is the rate of the hour in force). The
  feed's unit is `relativeFundingRate`, a share of the position per hour (`local_data/README.md` 3.3b).
- **When a row is known:** the row stamped H is the rate in force from H, published at H; the hourly bar [H, H + 1 h)
  reads it at its close; the row stamped H + 1 h belongs to the next bar (the backtest's rule, tested above).
- **Fetched when:** at each hourly cycle, after the candles (the cadence: hourly). The row the bar closing at H + 1 h
  needs was published an hour before its decision, so it is never late in the normal case; a daily bar reads its 24
  rows the same way.
- **Late or missing:** a missing hour after the retry: the previous rate stays in force for its one hour, then the
  bar's funding is empty and the instance holds; the next cycle's call returns the rows since the last received.
- **Warm-up:** the longest daily strategy of v8 warms 962 days, more than Kraken's rolling year: the warm-up rows are
  `local_data/krakenfutures_<COIN>_funding_1h.csv` (Kraken's own from 2025-12-10, Binance's declared stand-in before:
  the same rows as the backtest) and the API after the file's last row. So the file must be kept up to date on the
  host (the data map's improvement 4: the capture tool, daily), or a strategy warmed on old funding decides on
  rows the backtest never saw.
- **Records, restart, replay, mock:** as in the table; the file `session_NN/feeds/krakenfutures_<COIN>_funding_1h.csv`.
- **Every other series** takes the same path with its own fetcher and cadence: the perpetual's day (Kraken Futures
  analytics; daily, after 00:00 UTC), Fear and Greed (alternative.me; daily, used one day late), the S&P 500 and VIX
  (FRED; the next trading day, 23:00 UTC), DVOL (Deribit; daily, after 00:00 UTC), the trade count (computed from the
  candles: like the market, from Kraken's OHLC count; the live futures candles carry no count today:
  `ccxt_fetcher.py` sets it NaN).

**Each usable series' live call, measured** (stage d, 2026-12-18; the details in `data_map.md`, "Each series taken one
by one"):
| Series (feed) | Live call (public, no key) | Cadence | Measured: when the value is there | Known-at rule the backtest uses | Fits the hourly cycle? |
|---|---|---|---|---|---|
| Funding (`funding_rate`) | Kraken Futures `historicalfundingrates` or `tickers` | hourly | the row stamped H at H:00:00; the ticker by H:00:12 | row H in force [H, H + 1 h): read by the bar closing at H + 1 h | yes, an hour of margin |
| Trade count (`trade_count`) | **Kraken spot** OHLC (the live candles are the futures', without count) | per bar | the hour's count final 7 s after the hour, unchanged after | the bar's own count, at its close | yes, one more call a coin |
| The perpetual's day (`perp_*`, `open_interest`) | Kraken Futures analytics | daily (hourly buckets exist) | the current day's bucket is served while it forms; closed after 00:00 UTC | the day's row read by the daily bar closing at its end | yes (daily bars) |
| S&P 500, VIX (`sp500`, `vix`) | FRED csv | US trading days | the close of day D is not there at 01:17 UTC on D + 1; comes during D + 1 | stamped 23:00 UTC of the publishing day | yes |
| Fear and Greed (`fear_greed`) | alternative.me | daily | the day's value was 78 minutes overdue at 01:18 UTC (publication not at 00:00 sharp) | day D's value read from D + 1 (one-day delay) | yes, the delay covers it |
| DVOL (`dvol`) | Deribit `get_volatility_index_data` | daily | the current day's candle served while it forms | stamped at the day's end | yes |
| Coinbase (not built) | Coinbase Exchange candles | hourly | the hour's candle about 5 minutes after the hour | would need a 5-minute delay (one bar later) | only one bar late |
| Wikipedia views (feed built; live call not built) | Wikimedia pageviews | daily | the next day (hour not measured: 429) | a day late | yes (daily) |
| Bitfinex lending rate (feed built; live call not built) | Bitfinex candles | minute | at once | the candle's close | yes |
| CFTC (not built) | CFTC public API | weekly | Friday after the Tuesday's positions | stamped at publication | yes (weekly) |
| blockchain.com chain data | its charts API | daily | **10 days late** | | **no** |

**Which live steps prove it** (the steps the current bot went through; the operator: "we just need to do the same"):
| Step | Proof for a series |
|---|---|
| a test of the push path | the rows of a real file pushed hour by hour give every bar the value the backtest's pre-merge gives (as `tests/test_live_other_coins.py` does for the other coins) |
| `backtest` mode, Test 2 (`02_backtest_mode.md`) | a strategy reading the series: its records identical to the engine's on the same files |
| `mock` (`02_mock_mode.md`, stage 5) | P1: the replay on the recorded rows byte-identical; and the recorded rows equal to `local_data`'s on the hours both hold |
| `paper` | the real clock: every row received, its delay (`received_utc` - stamp), no hour missing, the replay identical |

**What it asks of the code** (session B owns the feed mechanism and its live path tonight; this list went to the
designer): (1) a series' cadence and scope declared beside its four rules; (2) `live/portfolio.py` accepts a feed whose
fetcher has a live source; (3) the cycle calls each such fetcher and pushes the rows stamped before the bar's close;
(4) the session's `feeds/` folder and its coverage, read by the replay; (5) D1 to D7 above.

## 6. What this card does not do
It does not list the series (`data_map.md`), judge a series' history or quality (`data_map.md`, the run records), or
count funding as a cost (a separate subject, the operator 2026-12-17).
