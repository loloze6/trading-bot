# Night 2026-12-18, session D: free data sources

**THE NEED (the night's, re-read at each stage):** "Make the live trading (the portfolio and its coins) stronger: a
higher yearly return at the accepted worst fall, on years not used to choose."
**This session's own need:** know what data exists for free, on the web, that a trading strategy on crypto perpetual
futures could read, each source really checked, so that the next data work goes to the right source first.

## State (updated at each stage)
- **Done:** stage 1 (cryptohftdata.com read and sampled; reported to "@parent"); stage 2a (derivatives) written.
- **Running:** nothing.
- **Next:** stage 2, the other kinds (trades and order book, on-chain, stablecoins, sentiment, macro, calendar events, volume).
- **Commit:** see the latest commit on `night20261218-data-sources`.

## Purpose and expected outcomes (written before the search)
The operator's plan, item 10: "c) list and prioritize each new data individually d) tackle one by one in terms of
source seeking : backtest history finding with data quality check AND how to retrive it live"; "For data fetching i
heard about cryptohftdata.com api but just fyi, i do not know if it fits our need. Hotherwise a full web research on
what is available for free should be needed."
What we are: 24 coins traded as perpetual futures on Kraken Futures, daily, 4-hour and hourly bars; a strategy is
chosen on 2016-2021 and judged on 2022 onward (`common/data_use.md`). The night before (`common/data_map.md`,
`runs/NIGHT_20261217_DATA_MAP_RUN.md`) checked 33 series; this session does not redo them, it extends them.
Expected outcomes, one of:
- (a) a free source gives a series of a kind we lack, with history in the choose years (2016-2021) on most of our
  coins, point in time, and a live path: it becomes the first data work;
- (b) the free sources only give short history (2023 on) or revised history for the kinds we lack: the next data
  work is to record live and wait, or to buy; said per kind;
- (c) a mix, per kind.

## How it was checked
Every fact comes from a page read or a sample fetched from this machine (address given). "Not checked" where not.
No key was created, asked for or used. A host the proxy refused is listed, not worked around. Samples stay in the
session's scratch directory (not committed: the licences of some sources forbid redistribution, and records stay
small); what came back is described here.

## Stage 1. cryptohftdata.com (read and sampled, 2026-12-17 23:20 to 23:42 UTC)

**Verdict in one line: free, clean, the venue's own series (it matches Kraken's own numbers exactly on the hour
checked), on all 24 of our coins, but its history starts on 2025-06-28: it adds 6 months of Kraken funding before
Kraken's own 12 months, and the tick trades and order book of Kraken Futures from mid-2025. It gives nothing in the
choose years (2016-2021), and it is an hourly file archive, not a live feed.**

| Fact | What was found | Where |
|---|---|---|
| What it is | an archive of exchanges' public feeds (WebSocket, some REST), recorded by its own collectors and published as one Parquet file per exchange, hour, coin and data type | home page `https://www.cryptohftdata.com/`; `https://www.cryptohftdata.com/llms.txt` |
| Who runs it | "currently run by an individual and is not incorporated"; no signed agreement; no uptime promise | `https://www.cryptohftdata.com/terms`, `/pricing` |
| Exchanges | Binance (spot, USD-M), Bybit, OKX, Bitget, Hyperliquid, Aster, Lighter, BitMEX (archive only, ends 2026-09-22), **Kraken spot and Kraken Futures** (archive name `kraken_derivatives`) | `/exchanges`, `/exchanges/kraken` |
| Series on Kraken Futures | tick trades (with the aggressor side and the order type: `Market`, `Liquidation`), full order book (snapshots and every change), ticker (24 h statistics), mark price with index price and funding rate, open interest, liquidations | `/exchanges/kraken`; sample below |
| Our coins | **all 24** perpetuals (`PF_<COIN>USD`) are in the symbol list (442 `PF_` symbols, 731 symbols in all) | `https://api.cryptohftdata.com/v1/symbols?exchange=kraken_derivatives&data_type=mark_price` |
| History | **from 2025-06-28** on Kraken (spot and futures), every data type; the probe found mark price and open interest at 2025-06-28 23:00 on 24 of 24 coins, trades on 22 (GRT, TRX: no trade that hour); liquidation files exist only for hours with a liquidation (none at 2025-06-28 23:00, 12 of 24 coins at 2025-12-01 12:00). "No history before 2025" for any exchange | `/exchanges/kraken` (coverage reviewed 2026-09-24); `/pricing`; probe `chd_probe.sh` (192 requests) |
| Grain | every message: about 11,500 rows an hour for BTC's mark price and open interest (one each ~0.3 s), 9,895 trades in BTC's hour 2026-12-16 12:00 | sample |
| Freshness | one file per hour, published "at one minute past each UTC hour" for the hour just closed: at 23:35 UTC the 22:00 hour was there, the 23:00 hour not. **Not a live feed** ("No real-time trading feed. Files are published hourly for historical research") | home page; `/pricing`; checked |
| Access | **free**, no paid plan; no account and no key: 60 files a minute per IP (the `ratelimit` headers say so: `limit=60`); a free account (a key) removes the limit and gives S3 bulk access. No key was made | `/pricing`; response headers |
| Terms | personal use and internal company use, "develop or test trading strategies for their own use" is allowed; files may be kept forever; **the data itself may not be shared or republished** (so no file of it in a shared repository beyond our own internal use); signals and models built from it are ours | `/terms` (updated 2026-10-06) |
| Reliability | each order book file replayed and sequence-checked at publication, a nightly audit; a public list of missing hours and corrections. **Kraken: missing hours on 2025-10-21 and 22, 2026-07-09 21:00 to 07-10 09:00, 2026-08-19 14:00 to 08-21 14:00, 2026-09-03 about 15:00 to 20:00, "several shorter gaps"**; Kraken Futures trades and liquidations had reconnect gaps before 2026-10-05 (a backfill "under review") | `https://www.cryptohftdata.com/docs/data-gaps-and-corrections` |
| Point in time | the values are recorded as they arrived (two clocks per row: its receive time in ns and the exchange's time), so they were known then; **but corrected files replace the old ones under the same name**: e.g. Kraken's funding rate was the "absolute" rate before 2026-09 and was rewritten to the "relative" rate for all history (before 2025-09-24 computed from the absolute rate and the index, "within about 0.2 %"). Corrections are of units, not of later knowledge | gaps and corrections page |
| Who cites it | not checked beyond its own pages (no independent review found in one search); its own comparison pages say paid archives (Tardis.dev, Kaiko) cover years before 2025 | `/vs`; web search |

**The sample (one hour, BTC's perpetual `PF_XBTUSD`, 2026-12-16 12:00 to 13:00 UTC), against Kraken's own APIs:**
| Series | cryptohftdata | Kraken's own | Agree? |
|---|---|---|---|
| Buy and sell volume (aggressor side, from 9,895 trades) | buy 408.0781 BTC, sell 180.027 BTC | analytics `cvd`: buy 408.0781, sell 180.027 | **exactly** |
| Open interest (first and last value of the hour) | 2,966.7417 then 2,920.7424 contracts | analytics `open-interest` hour bar: open 2,966.7417, close 2,920.7424 | **exactly** |
| Funding rate | -5.435095833333e-6 at the hour's start, then -2.98266666667e-7 | `historicalfundingrates`: 11:00 -5.435095833333e-6, 12:00 -2.98266666667e-7 | **exactly** (the ticker carries the rate in force) |
| Liquidations | 1 liquidation, 0.0152 BTC (also in the trades as order type `Liquidation`) | analytics `liquidation-volume`: 0.02 BTC | **no**: 0.0048 BTC missing in the archive, one hour seen |
Commands: `https://api.cryptohftdata.com/v1/download?file=kraken_derivatives/2026-12-16/12/PF_XBTUSD_{trades,open_interest,mark_price,liquidations,ticker}.parquet`;
`https://futures.kraken.com/api/charts/v1/analytics/PF_XBTUSD/{cvd,open-interest,liquidation-volume}?interval=3600`;
`https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD`.

**What it means for us (the three questions):**
- **History:** 2025-06-28 on: 18 months, all in the check years. For funding it extends Kraken's own (which keeps a
  rolling 12 months: on 2026-12-17 it starts 2025-12-17 09:00, checked tonight) back by about 6 months. For open
  interest and buy/sell volume, Kraken's own analytics already go back further (2022-03 to 2023-05). New to us:
  **tick trades and the full order book of the Kraken perpetual from 2025-06-28** (Kraken's analytics give book
  depth hourly from 2023-05-31 only, not the book itself).
- **Quality:** the venue's own market (the one we trade), point in time as recorded, with known missing hours listed.
- **Live:** no; an hourly file, a minute after the hour. The live bot would read Kraken's own API instead (the same
  numbers, at once). Useful as a check of what the live bot records, not as its feed.
- **Fits our need?** Not for choosing strategies (no choose years); useful later for execution and order-book
  questions on the venue itself, and for 6 more months of Kraken funding. Its own pages point to paid archives
  (Tardis.dev, Kaiko) for years before 2025.

Two facts found on the way (Kraken Futures' own API, tonight):
- **The market we trade did not exist before 2022-03-22**: the instruments list (`https://futures.kraken.com/derivatives/api/v3/instruments`,
  `openingDate`) gives 13 of our 24 perpetuals opened 2022-03-22, the others 2022-06 to 2023-05-30 (SHIB). Any
  derivatives series on the venue before that is either the older inverse contracts (5 coins, measured a poor
  stand-in the night before) or another exchange.
- Kraken Futures' chart candles: the inverse BTC contract's trades from 2020-02-26, its mark and index prices from
  2021-07-07; the linear perpetual's from 2022-03-22 (`https://futures.kraken.com/api/charts/v1/{trade,mark,spot}/PI_XBTUSD/1d`).
  The funding history API keeps 12 months for the inverse contract too (PI_XBTUSD: 2025-12-17 on, ends 2026-10-30).

## Stage 2. The search, kind by kind (2026-12-17 23:42 UTC on)
Rule for what to look at first: a kind's free sources are listed when they reach the choose years (2016-2021) on
our coins, or bring a series of a kind we lack, or are the venue's own; sources already in `common/data_map.md` are
not redone. Hosts reached from here in one probe (2026-12-17 23:45): public.bybit.com, OKX's API and its trade
archive (static.okx.com), Gate's archive (download.gatedata.org) and API, Bitfinex's API, KuCoin futures API,
Deribit (www and history), dYdX v4 indexer, Tardis.dev's API, Upbit, Bithumb, CFTC's public reporting, the US
Treasury, the Federal Reserve, Blockchair (API and dumps), mempool.space, GDELT, CoinGecko's free API, Binance's
archive (data.binance.vision). **Refused:** Binance's API (451), BitMEX's API and its public archive
(public.bitmex.com redirects to www.bitmex.com: 403), BLS (403), Farside (403), SoSoValue (403), CoinCap (no
answer), Coinalyze (401: key), DefiLlama's unlock API (402: paid), CoinPaprika history (402: paid).

### 2a. Derivatives: funding, open interest, liquidations, basis, implied volatility
| Source | Series | Our coins | History (first date) | Grain | Live | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|---|---|
| **Gate futures archive** `https://download.gatedata.org/futures_usdt/{funding_applies,mark_prices,trades,orderbooks}/YYYYMM/<COIN>_USDT-YYYYMM.csv.gz` | funding applied (8 h), mark price, trades, order book | funding: 22 of 24 from 2021-01 (INJ 2022-03, LDO 2022-07, SHIB 2021-05); BTC, ETH from 2019-11, LINK 2020-02, ADA 2020-11 | **2019-11** (BTC, ETH); **holes: 2019-12 and 2020-12 missing** for BTC, ETH, LINK | 8 h funding; trades tick | the API answers (`api.gateio.ws`, funding history) | free, no key | yes: a settled rate (row: timestamp, rate) | sampled: BTC 2020-01 rows `1577836800,0.0001`; probe of each coin's first month (binary search, then month by month for BTC, ETH, LINK, ADA in 2019-2020); URL pattern from Gate's announcement `https://www.gate.com/en/article/21688` |
| **Bybit public archive** `https://public.bybit.com/trading/<SYMBOL>/` | every trade of the perpetual with its side (`Buy`/`Sell` = aggressor) | **24 of 24** (USDT perps: BTC 2020-03-25, ETH, LTC, LINK 2020-10-21, BCH 2020-12, ADA, DOT, UNI 2021-03-18, most 2021, GRT 2021-12, LDO 2022-07, INJ 2022-08; SHIB as `SHIB1000USDT`); inverse BTCUSD, XRPUSD from **2019-10-01** | 2019-10 / 2021 median | tick, one file a day (yesterday's at hand: 2026-12-16 on 12-17) | Bybit's API refuses this machine (403, the night before) | free, no key | yes: trades are final | listing read for 24 coins; first rows of BTCUSDT 2020-03-25 read (`timestamp,symbol,side,size,price,...`) |
| Bybit public archive `premium_index/`, `spot_index/` | the perpetual's premium over the index (basis) | 11 inverse contracts only | BTCUSD 2019-10-01 to **2020-03-10** only (162 files) | | | free | yes | listing read |
| **Bitfinex API** `api-pub.bitfinex.com/v2/status/deriv/t<COIN>F0:USTF0/hist` | per minute: perpetual price, spot price (basis), mark, funding, open interest | 22 of 24 (not BCH, GRT; ALGO, ATOM under ALG, ATO): BTC 2019-08-22, ETH 2019-08-28, LTC, DOT 2020-10, LINK, UNI 2020-11, ADA, XLM 2021-02, most 2021-09 to 2022-02, LDO 2026-04, INJ 2026-07 | 2019-08 | 1 minute | yes, the same API, at once | free, no key | yes (snapshots as recorded) | first row per coin read; BTC rows 2020-01-01 and 2022-01-01 read. A small venue for perpetuals |
| **Bitfinex API** `stats1/pos.size:1m:t<PAIR>:long|short/hist` | **margin longs and shorts open on Bitfinex** (positioning, crowding) | BTC, ETH, LTC from **2016-11-06**; BCH 2017-08, XRP 2017-08, XLM 2019-08, ALGO 2020-03, LINK, DOT 2020-08, TRX, ADA 2020-09, UNI 2020-09, FIL 2020-11, DOGE, SOL 2021-05, AVAX 2021-08, SHIB 2021-11; none for AAVE, ATOM, CRV, GRT, INJ, LDO, NEAR | **2016-11** | 1 minute | yes, at once (last value 2026-12-17 23:44 at 23:46) | free, no key | yes (a count of positions at the time) | first row per coin read |
| **Bitfinex API** `candles/trade:1D:fUSD:p30/hist` | **the rate traders pay to borrow dollars (or BTC) for leverage** on Bitfinex: leverage demand, market-wide | one market series per currency (fUSD, fBTC from 2016-07-31; fUST 2018-12) | **2016-07** | 1 minute to 1 day | yes | free, no key | yes (traded rates) | first rows read |
| **Deribit API** `get_funding_rate_history?instrument_name=BTC-PERPETUAL` | funding of Deribit's perpetual, hourly, with the index | BTC (ETH not checked) | **2019-04-30** (BTC; bisection) | 1 hour | yes, at once | free, no key | yes | rows read for 2019-06, 2020-06, 2021-06, 2023-06, 2025-06 |
| Deribit history `history.deribit.com/.../get_last_trades_by_currency_and_time?kind=option` | every option trade with its implied volatility | BTC (others not checked) | **2024-11-21** only (bisection; older periods return nothing, also on `www.deribit.com`) | tick | yes | free | yes | rows read; DVOL (from 2021-03) already in the map |
| Binance archive `data/option/daily/BVOLIndex/` | Binance's BTC and ETH volatility index | BTC, ETH | 2023-06-20 | | Binance's API: 451 | free | yes | listing |
| Binance archive `data/option/daily/EOHSummary/` | options summary per hour | BTC, ETH, BNB, DOGE, XRP | 2023-05-18 to 2023-10-23 only | | | free | | listing |
| Binance archive `data/futures/cm/daily/liquidationSnapshot/` | liquidations of coin-margined contracts | some | 2023-06-25 to 2024-10 (stopped) | | | free | | listing |
| OKX API `public/funding-rate-history` | funding | all | about 3 months back only (2026-09-15 on, paged) | 8 h | yes | free | yes | paged |
| OKX archive `static.okx.com/cdn/okex/traderecords/trades/daily/...` | trades of OKX perpetuals | BTC checked | between 2021-09-15 and 2021-10-01 (2021-10-01 there, 2021-09-15 not) | tick, daily file | yes (API) | free | yes | probed |
| KuCoin futures API `contract/funding-rates` | funding | BTC checked (XBTUSDTM) | answers for 2020-09 to 2023-11 (one call) | 8 h | yes | free | yes | one call, length only |
| **CFTC** Commitments of Traders `publicreporting.cftc.gov/resource/6dca-aqww.json` | positions of large traders in CME bitcoin futures, weekly (Tuesday's positions, published the Friday after) | a market reading (BTC; ether from 2021 not checked) | CME BTC **2018-04-10** (legacy report), Cboe BTC 2017-12-19 to 2019-04-30 | weekly | yes, every Friday | free, no key | yes if read at its publication date (Friday), not at its report date (Tuesday) | queried (dates and counts per market) |
