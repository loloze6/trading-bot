# `local_data/` — data cache: what is here, what is not, and how to get it

This directory is the flat CSV cache that every `BaseFetcher` subclass reads and writes.
The **loose CSVs at this directory's root are committed** to the repo. **Every
subdirectory is excluded** by `.gitignore` (`trading-bot/local_data/*/`), as is one
oversized root file. This README exists so that exclusion is recoverable rather than
mysterious.

---

## The holdout (updated 2026-11-18)

The sealed holdout is the range `holdout_range` in `trading-bot/config/campaign_data_policy.yaml`, read by every guard.
Since 2026-11-18 it is 2027 H1: the 2026 H1 holdout was opened that day, on the operator's go, for the test of the
research's paying ideas on unseen dates (`holdout_consumed_by: [unseen_run]`;
`strategy_designer_v2/steps_cards/runs/UNSEEN_RUN.md`). The daily Kraken files run to 2026-11-17; the hourly ones to
2025-12-31. (The earlier warnings of this section, about 2026 H1, are in git history.)

## Coverage: which dates each file was fetched for (`coverage.yaml`)

Data gathering and backtesting are separate (operator, 2026-11-18; `trading-bot/data/coverage.py`):
- **A data tool** fetches from an exchange, writes a file here, and records in `coverage.yaml` the days it fetched:
  `tools/extend_kraken_daily.py` (the latest daily bars), `tools/ingest_kraken_archive.py` (Kraken's archive files),
  `tools/derive_kraken_bars.py` (the 4h Kraken files, built from the hourly ones only, UTC blocks from 00:00, their
  coverage that of the hourly file; 2026-11-21, proof `strategy_designer_v2/steps_cards/runs/NIGHT3_4H_DATA.md`),
  and any fetcher that saves what it fetched.
- **A backtest reads the files here only, never an exchange.** Its days, warm-up included, must be inside the file's
  coverage; otherwise it stops: "not fetched: run the data tool". Inside a covered range, a hole in the file is the
  exchange's own (Kraken's hourly files leave out the hours without a trade) and is read as it is.
- `start: null` means from the exchange's first data for the pair: the Kraken files come from Kraken's complete
  archive, so before a file's first row the pair did not trade on Kraken.
- Since 2026-12-17 (the data map) the same rule covers the auxiliary feeds fetched from outside (funding, fear and
  greed): a backtest reads their files here only, inside their coverage (`core/backtester.py`, `outside_source`). A
  feed computed from files already here (the market, the recorder's whale features) is computed as before.

---

## 1. What is NOT in this repo, and why

| Path | Size | Why excluded |
|---|---|---|
| `Kraken_batch/` | **15.3 GB**, 7,582 files (was 32 GB / 25,522 — see §1.1) | Bulk Kraken archive. Far past any practical repo size. |
| `Kraken_funding_rates/` | **436 MB**, 480 CSVs | Bulk Kraken funding export. Size, plus no provenance record (see §2.2). **Confirmed present on Jeremy's Windows machine 2026-09-03** (exact match: 436 MB, 480 CSVs, same schema) — git-untracked, so it simply does not travel to a fresh clone or the fork's Mac; not pruned, not lost. |
| `holdout_sealed/` | **1.9 GB** | **SEALED single-use holdout** — see the section above. Excluded twice over: by `trading-bot/local_data/*/` and by a dedicated `**/holdout_sealed/` rule. |
| `BTCUSDT_1m.csv` | **177,664,416 bytes (≈169 MiB)** | Exceeds **GitHub's 100 MB per-file hard limit**. A push containing it is rejected outright — this is not a soft warning, it blocks the push. **Present on disk — see §2.3, it is not reconstructible from anything else here.** |

`Kraken_batch/` now contains `master_q4/` only — 15.3 GB, 7,582 files: the static year-end
OHLCVT bulk export, at resolutions **1, 60, 240, 720 and 1440 minutes**, plus one
non-conforming `BTCUSD_Daily_OHLC.csv`. This is the directory the ingest tool consumes.

### 1.1 Disk prune, 2026-07-26 (dispatch C1)

15.71 GB was deleted from this directory to recover disk space (free space on `C:` was
down to 0.12 GB). **Nothing deleted was a unique source.** What went, and why:

| Deleted | Size | Why it was safe |
|---|---|---|
| `master_q4/*_5.csv`, `*_15.csv`, `*_30.csv` | 10.37 GB, 4,445 files | Pure downsamples of the retained `_1` files, and **unused** — see the verification below. Re-derivable locally, or re-obtainable from Kraken (§2.1). |
| `Kraken_batch/__MACOSX/` | 2.04 MB, 12,028 files | macOS `._*` resource-fork junk from unzipping on macOS. Not data. (Byte-sum; a `du -sh` reads ~16 MB because 12,028 stubs of ~163 B median each occupy one cluster apiece.) |
| `Kraken_batch/q1_26/` | 5.34 GB, 1,467 files | Superseded **and** holdout-range — see §1.2. |

**`_1` is retained as the reconstruction base.** Every deleted resolution is a strict
aggregation of it, so `_5`/`_15`/`_30` can be rebuilt offline by resampling `_1` — no
download, no network, no holdout exposure. Deletion was scoped to resolutions that were
**both** reconstructible from a retained finer file **and** unused.

**The "unused" claim was verified against real consumers, not asserted.** There are three
live references to `master_q4/`, and each reads a *retained* file:

1. `trading-bot/tools/ingest_kraken_archive.py:281` sets the archive dir, and `:130` builds
   `{pair}_{resolution}.csv` at `RESOLUTION_MINUTES = 60` (`:89`). No caller overrides that
   default — reads `_60`.
2. `trading-bot/tests/test_kraken_archive_ingest.py:32` points at the same directory.
3. `strategy-research/config/campaign_queue.yaml:31` pins `master_q4/*_1440.csv`.

Zero path references to `_5.csv` / `_15.csv` / `_30.csv` exist anywhere in the repo.
`strategy-research/protocols/escalation_tf_15m.json` was checked specifically as the one
plausible consumer: it declares `"timeframe": "15m"` but carries no data path and is
derived from `baseline_v1.json`, so it never sourced `_15.csv`. All three consumer paths
were re-confirmed to resolve after the prune, and the retained set was verified
byte-identical before and after (7,581 files / 16,384,726,678 bytes).

### 1.2 `Kraken_batch/q1_26/` — deleted, was holdout-range

5.34 GB across 1,467 CSVs of Q1-2026 Kraken **Trades** (time-and-sales, not OHLCVT), with
timestamps inside the frozen holdout range, stored in the in-sample tree. Deleted
2026-07-26, unread. It was removed rather than relocated because it was **superseded for
every purpose**: the sealed tranche already holds the same 1,467 pairs as finished OHLCVT
(B1-R: only-in-q1_26 = 0, only-in-sealed = 0, in-both = 1,467), so aggregating it could
only have regenerated data that already exists in final form. Its removal also closes the
contamination vector filed as ledger **G8** — holdout-range bytes sitting beside an active
ingest source — by eliminating the bytes. Re-obtainable from Kraken if ever needed
(§2.1), but **do not re-download it**: it is inside the frozen holdout range (§0).

---

## 2. How to obtain each excluded set

### 2.1 `Kraken_batch/master_q4/` — Kraken bulk historical OHLCVT

**Source (verified, not guessed):** Kraken Support, *"Downloadable historical OHLCVT
(Open, High, Low, Close, Volume, Trades) data"* —
<https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data>
(index page: <https://support.kraken.com/sections/360009899492-csv-data>). Distributed as
ZIP bundles via Google Drive links published in that support article, covering every pair
from the beginning of each market, at intervals 1/5/15/30/60/240/720/1440 minutes, with
quarterly incremental updates. Provenance recorded in
`strategy-research/engineering/sessions/session_reports/20260721_breadth_download_recon.md:151` and
schema-confirmed in `20260722_kraken_ingest_audit.md:28-53`.

**Format:** headerless, 7 columns —
`unix_timestamp(seconds,UTC), open, high, low, close, volume, trade_count`. Filenames are
`{KRAKEN_TICKER}_{RESOLUTION_MINUTES}.csv`, flat inside `master_q4/`. Kraken uses legacy
base tickers: **`XBT`** for Bitcoin, **`XDG`** for Dogecoin.

**Coverage caveat:** the export is static and terminates **2025-12-31 23:59 UTC**. It is
not a live feed. Kraken's own caveat also applies — *"the OHLCVT data only includes
entries for intervals when trades happened"* — so a gap in a thin pair is a real-market
fact, not a fetch failure.

**Note:** the ~7-month gap between the archive cutoff and the present falls inside the
frozen holdout range. Do not fill it. See §0.

Once downloaded, unzip to `trading-bot/local_data/Kraken_batch/master_q4/` — the ingest
tool hardcodes that path (`trading-bot/tools/ingest_kraken_archive.py:281`).

**What is on disk is a subset.** The upstream ZIPs carry all eight intervals; this cache
retains **1, 60, 240, 720, 1440** only. The `5`, `15` and `30` minute files were pruned
(§1.1). Two ways to get them back, cheapest first:

1. **Resample locally from the retained `_1` files** — no download, no network, and no risk
   of straying past the 2025-12-31 archive cutoff into the frozen holdout. The `_1` files
   are the reconstruction base and are kept precisely for this.
2. **Re-download and re-unzip** the same Kraken bulk ZIPs linked above; they are static and
   still contain every interval. Unzipping on macOS recreates the `__MACOSX/` junk
   directory — delete it, it is not data.

Both routes are bounded by the archive's own **2025-12-31** cutoff, so neither can
introduce holdout-range data. The `q1_26` Trades tranche came from the same support
article's Q1-2026 export; **do not re-obtain it** (§0, §1.2).

### 2.2 `Kraken_funding_rates/exports/` — 480 × `PF_*USD.csv`

**Machine scope confirmed 2026-09-03 (CUL-197):** present on Jeremy's Windows
machine, exact match to every figure below (436 MB, 480 CSVs, same schema,
same `__MACOSX`/`exports` layout) — and git-untracked (0 files in the
index), which is the whole explanation for its absence on any other clone
(a fresh checkout, or the fork's Mac). Not pruned, not lost, not drift; a
docs-vs-disk mismatch only existed relative to machines that were never
going to have it.

**⚠️ NO PROVENANCE RECORD.** This is filed as **ledger item G7**
(`strategy-research/engineering/sessions/session_reports/20260725_funding_recost_feasibility.md:503-509`).
Stated honestly: there is **no README, no manifest, and no emitting fetcher** anywhere in
`trading-bot/data/fetchers/` that produces these files. `ls -a` on the directory yields
only `__MACOSX` and `exports`. Nobody recorded where or when they came from, so the
account below is *reconstruction*, not documentation.

**What was measured** (per G7): schema is
`timestamp, tradeable, absolute_rate, relative_rate` — **not** the
`timestamp, funding_rate` schema this codebase's loaders require. Cadence is
predominantly **1 hour** (29,279 one-hour gaps vs 1,145 four-hour, measured on
`PF_XBTUSD`), not the 8-hour Binance convention. Coverage begins **2022-03-22**. Naming
is `PF_{BASE}USD.csv` — Kraken Futures perpetual symbols.

**Most likely source**, consistent with those properties: the Kraken Support **"Export
funding rates"** UI action —
<https://support.kraken.com/articles/export-historical-funding-rates> — which delivers a
ZIP of per-pair CSVs "since inception". Whether it requires an authenticated Kraken
session was never confirmed
(`20260721_breadth_download_recon.md:156`, flagged open at `:160`). **Treat this
attribution as unverified until someone re-runs the export and diffs the output against
what is on disk.**

**Consequence:** this archive is currently **structurally unloadable** — wrong filename
convention, wrong schema, wrong cadence, and its 2022-03-22 start cannot reach the
2019-12 start of the funding-analysis window. It is not a drop-in substitute for the
Binance `*_funding_8h.csv` files that *are* committed here.

### 2.3 `BTCUSDT_1m.csv` — regenerate, do not download

**Retained on disk; excluded from the repo only by size.** It was a candidate in the
2026-07-26 prune (§1.1) and was withdrawn before deletion, for a reason worth stating
explicitly because §1.1 emphasises `_1` as "the reconstruction base": **that base is
Kraken, and this file is Binance.** `master_q4/*_1.csv` cannot regenerate it. The two are
different venues with different prints, and substituting one for the other would
reintroduce exactly the fee/venue mismatch Phase 1 closed. Deleting this file would
therefore have cost an API re-fetch, not a local resample — so it stays.

Produced by `CcxtFetcher` against Binance at 60-second resolution. `exchange="binance"`
takes the **un-prefixed** cache key (`ccxt_fetcher.py:120-121`), so the file lands back at
exactly this name:

```python
# run from trading-bot/
from data.fetchers.ccxt_fetcher import CcxtFetcher

CcxtFetcher(
    start_date="2018-01-01",
    end_date="2025-12-31",          # STOP HERE — 2026 H1 is the frozen holdout
    symbols=["BTCUSDT"],
    candle_interval_seconds=60,
    exchange="binance",
    localStorage=True,
    data_dir="local_data",
).get_data()
```

`BaseFetcher` gap-fills incrementally, so a partial file is topped up rather than
refetched. Expect a long run — this is ~178 MB of 1-minute bars over paginated
1000-row calls.

`data.binance.vision` (Binance's free public bulk archive, no registration) is the faster
route for the same bytes. It is acceptable **for BTCUSDT_1m specifically**, since that
series is already Binance-sourced. It is **not** acceptable as a substitute for
Kraken price data — mixing venues reintroduces the fee/venue mismatch Phase 1 closed
(`20260721_breadth_download_recon.md:162`).

---

## 3. What IS in this repo

All files below are loose CSVs at this directory's root, committed and published.

### 3.1 Binance spot OHLCV — `CcxtFetcher`

`AVAXUSDT_1h.csv`, `AVAXUSDT_4h.csv`, `BTCUSDT_1d.csv`, `BTCUSDT_1h.csv`,
`ETHUSDT_1d.csv`, `ETHUSDT_1h.csv`, `SOLUSDT_1h.csv`, `SOLUSDT_4h.csv`

Produced by `trading-bot/data/fetchers/ccxt_fetcher.py:36` with `exchange="binance"`
(default, `:54`). Cache key is `{prefix}{symbol}_{ccxt_timeframe}` where the prefix is
**empty for Binance** and `{exchange_id}_` otherwise (`ccxt_fetcher.py:101-121`) — that
backward-compatibility carve-out is why these are un-prefixed while the Kraken files
below are not.

### 3.2 Kraken spot OHLCV — `ingest_kraken_archive.py`

19 files: `kraken_{AAVE,ADA,AVAX,BTC,DOGE,ETH,INJ,LINK,LTC,NEAR,ONDO,SOL,SUI,TAO,TRX,UNI,XMR,XRP,ZEC}USD_1h.csv`

**Not** live-fetched. Converted from `Kraken_batch/master_q4/` (§2.1) by
`trading-bot/tools/ingest_kraken_archive.py` — see `:281` (archive path), `:240-248`
(per-asset ingest), `:110-130` (source-ticker mapping). The tool remaps Kraken's legacy
source tickers to market-standard store symbols (`XBT`→`BTC`, `XDG`→`DOGE`,
`ingest_kraken_archive.py:20`) and writes into the `kraken_`-prefixed `CcxtFetcher` cache
slot, so the fetcher layer reads them transparently. Coverage inherits the archive's
2025-12-31 cutoff.

Daily files: the same 19 coins as `kraken_<COIN>USD_1d.csv`, and since 2026-11-26 20 more
(`kraken_{ALGO,ATOM,BCH,COMP,CRV,DASH,DOT,ETC,FET,FIL,GRT,LDO,OCEAN,PEPE,SHIB,SNX,STORJ,XLM,XTZ,YFI}USD_1d.csv`), from
Kraken's newer full archive (to 2026-09-30, read by byte ranges) then the public OHLC API
(`strategy_designer_v2/steps_cards/runs/DATA_COINS_RUN.md`).

**Coins outside the first 39** (daily, hourly and four-hour files, by `live_preparation/coin_choice/helper/prices.py`'s
source rule: Kraken spot when its history is the longest, else Kraken Futures' `PF_<COIN>USD` candles when within 90
days of the longest, else Binance spot `<COIN>USDT`; every file named `kraken_<COIN>USD_<bar>.csv`, its source in
`coverage.yaml`):
- 2026-12-07, the coin-choice replay: ALICE, APT, ARB, AXS, BAT, CFX, ICP, PAXG, QNT
  (`strategy_designer_v2/steps_cards/runs/COIN_CHOICE_REPLAY_RUN.md`);
- 2026-12-18, the 18 venue coins read on 2026-12-17 (fetched again, the files identical in rows, first and last bar
  and source to that night's): OP, SAND, DYDX, QTUM, JASMY, FLOW, GALA, STX, MANA, CHZ, EGLD, LPT, SUSHI, RUNE, ENS,
  IMX, APE, CVX; 54 files, 114 MB (`strategy_designer_v2/steps_cards/runs/NIGHT_20261218_COINS_RULES_RUN.md`, task 2).
  The command (from `live_preparation/coin_choice/helper/`, a venv with `requirements.txt`): `VENV_PYTHON coin_choice.py
  prices --coins <COINS> --out <DIR> --daily-until 2026-11-26 --hourly-until 2026-11-26 --python VENV_PYTHON`
  (a coin with a daily file is skipped).
- 2026-12-18, the hourly and four-hour files of the 7 coins that had a daily file only (COMP, ETC, OCEAN, SNX, STORJ,
  XTZ, YFI): Kraken's archive to 2025-12-31, then its quarterly archives to 2026-11-26; 14 files, 56 MB
  (`strategy_designer_v2/steps_cards/runs/night_20261218/coins_rules/hourly_7.py`); their daily files unchanged.

### 3.2b Kraken Futures' prices and the joined series (2026-12-22; topic 09 of the cards)

| Files | What they hold | Written by |
|---|---|---|
| `krakenfutures_<SYMBOL>_price_1h.csv` (66 coins, 127 MB, in git) | The hourly candles of the perpetual the bot trades (`PF_<COIN>USD`), from its first day (2022-03-23 for the oldest); an hour without a trade is a flat candle with a volume of 0. No hour is missing on 65 coins; FET has a hole of 116 days | `tools/fetch_kraken_futures_candles.py` (public, no key; append-only; every finished day until yesterday) |
| `joined/kraken_<SYMBOL>_<1h, 4h, 1d>.csv` (about 480 MB, **not in git**: computed from the files here) | One series: spot's price until the day before the coin's first full day of unbroken history on Kraken Futures, Futures' price from it; spot's volume and trade count throughout | `tools/join_kraken_prices.py`: run it once on a new machine (about 40 s), and after a tool above added days |

A run reads spot unless its setting says `joined` (`data/price_series.py`): the environment variable `PRICE_SERIES`,
written in a backtest protocol's field `price_series`. The live bot reads the same series when its portfolio file says
`"price_series": "joined"` (`live/candles.py`; `live_preparation/02_market_data.md`, "The price series").
**To bring it up to date:** `python tools/extend_kraken_hourly.py` (spot's hours; a file already past Kraken's last
quarterly archive continues once its own last day, rebuilt from the trades, equals it), `python
tools/fetch_kraken_futures_candles.py`, `python tools/derive_kraken_bars.py`, then `python tools/join_kraken_prices.py`.
Checked on 2026-12-22 on every bar of the files, by a second route: before the join equal to spot's rows, from it equal
to Futures' prices with spot's volume; no spot bar lost.

### 3.3 Funding rates — `FundingRateFetcher` (**Binance convention**)

`AVAXUSDT_funding_8h.csv`, `BTCUSDT_funding_8h.csv`, `ETHUSDT_funding_8h.csv`,
`SOLUSDT_funding_8h.csv`

Produced by `trading-bot/data/fetchers/funding_rate_fetcher.py:51` with
`exchange_id="binance"` (default, `:69`; class docstring `:57`). Cache key is
`{symbol}_funding_8h` (`:106-108`) — note this key is **not** exchange-qualified, unlike
`CcxtFetcher`'s, so a second-venue funding fetch would silently overwrite these.

These are **Binance perpetual-futures funding**: three settlements per day at an 8-hour
cadence. Do not conflate them with the Kraken `PF_*USD.csv` archive in §2.2, which is a
different venue, a different schema, and a ~1-hour cadence. Inception dates:
BTCUSDT 2019-09-10, ETHUSDT 2019-11-27 (`campaign_data_policy.yaml:26-27`).

### 3.3b Funding on the Kraken venue — `krakenfutures_<SYMBOL>_funding_1h.csv` (2026-12-17)

The funding a backtest on the Kraken venue reads (feed `funding_rate`: `data/feed_registry.py` routes `kraken` to
`krakenfutures`), one file per coin with a Kraken daily bar file (48 on 2026-12-17). Columns `timestamp,
funding_rate, mark_price` (mark price empty). **`funding_rate` is a rate per hour**, as a share of the position:
positive, longs pay shorts. **On a bar, the engine gives the funding paid over the bar** (2026-12-17: the rates in
force during it summed, each weighted by its hours there; `data/data_manager.py` `accrue_on_grid`): an hour's rate on
1h bars, the day's funding on 1d bars. Written by `tools/capture_krakenfutures_funding.py --all --lookback-days 400
--stand-in binance`; append-only (rows already here never change). Two sources, each range recorded in
`coverage.yaml` with its source:
- **Kraken Futures' own hourly rates** (`relativeFundingRate`, through ccxt), from the first hour its API still
  serves: the API keeps a rolling ~12 months (on 2026-12-17: from 2025-12-10 09:00). **Run the tool at least every
  few months**, or the hours between two runs that fall out of the window are lost.
- **Before it, a declared stand-in**: the same coin's Binance USD-M perpetual (`<COIN>USDT`, or `1000<COIN>USDT`),
  from Binance's public archive (`data.binance.vision`, monthly files), its rate for its interval (8 h, or 4 h on some
  coins) divided by the interval's hours; rows stamped at Binance's settlement times. From each contract's listing in
  the archive (BTC 2020-01-01; most coins 2020; the latest 2024). Measured difference with Kraken's own
  (`live_preparation/01_funding_check.md`): same size and sign, daily correlation 0.59, Kraken cheaper for a long by
  about 0.011 % a day.

Before a file's first row no rate was fetched: a backtest window (warm-up included) before it stops with "not fetched".
**Why this can't leak:** a funding rate is fixed at the instant it is stamped (Kraken: the hour it applies from, the
ticker's current rate, checked 2026-12-17 00:16 UTC; Binance: its settlement) and its published history is not
revised; the engine attaches a rate to the first bar starting at or after its stamp (window 0, delay 0) and carries
it forward until the next one. The map of every kind of data: `strategy_designer_v2/steps_cards/common/data_map.md`.

### 3.3c Buying against selling volume — `binance_<PAIR>_taker_1d.csv` (2026-12-17)

The volume bought by takers (orders that crossed the spread to buy) and the whole volume, per day, of the coin's
Binance spot pair against USDT (`timestamp, taker_buy_volume, taker_total_volume`, coin units), one file per coin with a
Kraken daily bar file (47 of 48 on 2026-12-17; first days: BTC, ETH 2017-08, most coins 2019-2020; XMR ends 2024-02-20,
OCEAN 2024-07-01, STORJ 2026-09-03, delisted there). Written by `tools/fetch_taker_volume.py` from Binance's public
archive (monthly files; to the last complete month), append-only, its days in `coverage.yaml`. Why Binance: our Kraken
bars carry no aggressor side (`data/fetchers/taker_volume_fetcher.py`). Feeds `taker_buy_volume`, `taker_total_volume`:
a row stamped D holds [D, D + 1 day), attached only to a bar closing at or after D + 1 day: **daily bars only**.
**Why this can't leak:** a day's volumes are that day's trades, final at its end; the archive's files are not revised.

### 3.3d The venue perpetual's day — `krakenfutures_<SYMBOL>_analytics_1d.csv` (2026-12-17)

What the coin's Kraken Futures perpetual (`PF_<COIN>USD`, the live bot's market) recorded each closed day, from Kraken
Futures' public analytics API (no key, whole history kept): `perp_buy_volume`, `perp_sell_volume` (takers' buying and
selling volume, coins), `liquidation_volume` (positions closed by force, coins), `open_interest` (contracts open at the
day's end, coins; from 2023-03-07). From 2022-03-23 for the first coins, 2023 for INJ, LDO, SHIB, SUI; 48 files.
Written by `tools/fetch_kraken_futures_analytics.py`, append-only, closed days only, coverage recorded. Feeds of the
same names: a row stamped D holds [D, D + 1 day), attached only to a bar closing at or after D + 1 day: **daily bars
only**. Left out: the API's `cvd` (a running total from the query's start: not a history) and its basis (rounded to
0.01 %; the funding rate carries it). **Why this can't leak:** closed days only; closed buckets are not revised
(checked twice 30 minutes apart, 2026-12-17).

### 3.3e Traditional markets — `fred_SP500_1d.csv`, `fred_VIXCLS_1d.csv` (2026-12-17)

The S&P 500's and the VIX's daily closes from FRED (no key; `timestamp, sp500` / `timestamp, vix`; US trading days),
market-wide feeds `sp500`, `vix` (the same value for every coin). Written by `tools/fetch_macro.py` (S&P 500 from
2016-12-19: FRED keeps 10 years; the VIX from 2016-01-04 as fetched, FRED has it from 1990), coverage recorded.
**Why this can't leak:** a market close is final once published; each row is stamped at 23:00 UTC of the day FRED
publishes it (the next US trading day; the observation day is the column `date`), so a bar reads it only when it
closes after that time (on daily bars: the bar of the next trading day reads the previous trading day's close). Note: FRED drops a client announcing itself as "research-client"; the tool uses the requests library's agent.

### 3.3f Crypto's implied volatility — `deribit_DVOL_BTC_1d.csv` (2026-12-17)

Deribit's DVOL index of bitcoin (no key; `timestamp, date, dvol`), the options market's expected volatility of bitcoin
over 30 days in percent a year, a market-wide feed `dvol` (the same value for every coin). One row a day from
2021-03-24 (the index's first day), **stamped at the day's end** (00:00 UTC of the next day: the daily candle's close,
which equals the index's value at that instant, measured 2026-12-17); the current day is not written. Written by
`tools/fetch_dvol.py`, coverage recorded. **Why this can't leak:** each value is the index's at its stamp; the first
bar that starts at or after the stamp reads it (on daily bars, day D reads the value at D's start, the end of D - 1). Two fetches on 2026-12-17 gave the same 2,093 days.

### 3.3g The price of leverage — `bitfinex_fUSD_p30_1d.csv` (2026-12-18)

Bitfinex's 30-day dollar lending rate (no key; `timestamp, date, bitfinex_usd_lending`), a rate per day: what traders
pay to borrow dollars for margin, market-wide. One row a day from 2016-07-31 (12 days missing, 9 after Bitfinex's hack
of 2016-08; 31 days at exactly 0 in 2016-2017), **stamped at the day's end** (the daily candle's close, the last loan of
the day); the current day is not written. Written by `tools/fetch_bitfinex_lending.py`, coverage recorded. **The data
side only:** no feed name yet in `data/feed_registry.py` (left to the feed mechanism's merge, 2026-12-18). **Why this
can't leak:** a day's last traded loan is final at the day's end, the row's stamp.

### 3.3h US yields — `fred_DGS10_1d.csv`, `fred_DGS2_1d.csv` (2026-12-18)

The 10-year and 2-year Treasury yields from FRED (no key; `timestamp, date, us_10y_yield` / `us_2y_yield`), percent,
market-wide, from 2016-01 (the files; FRED has decades). Stamped like the S&P 500 (3.3e): the close of day D at 23:00 UTC
of the next trading day, when FRED publishes it. **Point in time:** FRED does not revise them (2016-2021 as published on
2022-01-03 equal today's on 1,501 of 1,501 days each); the revised dollar index and Nasdaq are left out. Written by
`tools/fetch_macro.py --feeds us_10y_yield us_2y_yield`, coverage recorded. **The data side only:** `DATA_SERIES` in
`data/fetchers/macro_fetcher.py`, no feed name yet (left to the feed mechanism's merge).

### 3.3i Attention — `wikipedia_<SYMBOL>_views_1d.csv` (2026-12-18)

Each coin's English Wikipedia article's daily views by people (Wikimedia's pageviews API, agent `user`, no key;
`timestamp, date, wiki_views`), **the article's and every title redirecting to it, summed** (a renamed article keeps its
old views under its old title). The 8 coins whose history is whole and unbroken (BTC, ETH, LTC, DOGE, XRP from
2015-07-01; BCH 2017-07, FIL 2017-08, ALGO 2021-02); a day without a row in the API is 0. **Stamped at the end of the
next day** (00:00 UTC of D + 2): Wikimedia publishes a day during the next one. Automated traffic is split out only from
2020-05 (8 to 22 % of the people's count since). Written by `tools/fetch_wikipedia_views.py` (slow: Wikimedia
rate-limits this host), coverage recorded. **The data side only:** no feed name yet (left to the feed mechanism's merge).

### 3.4 Sentiment — `FearGreedFetcher`

`fear_greed_daily.csv` — produced by `trading-bot/data/fetchers/fear_greed_fetcher.py:54`,
cache key `fear_greed_daily` (`:91-93`). Source is alternative.me's Fear & Greed index,
daily, history starts 2018-02-01 (`campaign_data_policy.yaml:25`).

### 3.5 Reproducing the funding-carry analysis

`strategy-research/engineering/sessions/session_reports/20260725_funding_carry_magnitude.md` is fully
reproducible from what is committed here — it needs **no excluded data**. It consumes
exactly two files, both present:

- `trading-bot/local_data/BTCUSDT_funding_8h.csv`
- `trading-bot/local_data/ETHUSDT_funding_8h.csv`

Run `strategy-research/tools/measure_funding_carry.py` (input paths declared at `:4-5`,
resolved at `:29-42`, columns used: `timestamp`, `funding_rate`). The daily-aggregation
semantics it mirrors live in `trading-bot/data/feed_registry.py`
(`build_daily_funding_series`). The report's own window is bounded to exclude the frozen
holdout range and the sealed Kraken Q1 tranche
(`20260725_funding_carry_magnitude.md:60`, `:240`).

---

## 4. `.gitignore` policy for this directory

The rule is **deny-by-default on subdirectories**:

```
trading-bot/local_data/*/          # every subdirectory, present and future
**/holdout_sealed/                 # belt-and-braces on the sealed holdout
trading-bot/local_data/BTCUSDT_1m.csv
```

This is deliberately *not* an enumeration of the three known bulk directories. A new bulk
directory dropped in here later is excluded automatically, without anyone remembering to
update a list. If you add a small file at this directory's **root**, it will be published
— check its size first.
