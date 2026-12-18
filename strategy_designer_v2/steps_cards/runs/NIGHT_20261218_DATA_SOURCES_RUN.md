# Night 2026-12-18, session D: free data sources

**THE NEED (the night's, re-read at each stage):** "Make the live trading (the portfolio and its coins) stronger: a
higher yearly return at the accepted worst fall, on years not used to choose."
**This session's own need:** know what data exists for free, on the web, that a trading strategy on crypto perpetual
futures could read, each source really checked, so that the next data work goes to the right source first.

## State (updated at each stage; 2026-12-18 01:32 UTC)
- **Done (all committed):** stage 1 (cryptohftdata.com, read and sampled); stage 2, every kind (2a to 2i);
  stage 3, seven measures against Kraken's own or the venue's first trade (Gate funding; Binance perpetual flow;
  Bitfinex positions; Deribit funding; Binance announcements; basis and open interest across venues; Binance's
  price before Kraken's listing) and the archive's freshness; the general rule ("@parent"'s question); stage 4, the
  table and the first source per kind. Reported to "@parent": stage 1 (23:44), the table (00:16), the Bitfinex
  correction (00:21), the rule (01:20).
- **Running:** nothing. A scheduled check-in at 07:05 UTC (`trig_0197hdCRjmdfusSeQvjCb9CG`).
- **Done also (02:50-03:05):** events known in advance redone on "@parent"'s rule (free and stamped at publication; DefiLlama moved to not free, $300/month): Kraken's status page (2016 on, announced and planned times), its derivatives delisting page, support centre and blog.
- **Next:** at 07:05, Coin Metrics snapshot 2 (`coinmetrics_revisions.py snap <cache> t0705`, then `compare <cache>
  t0105 t0705`; snapshot 1 is in the session's scratch cache: if it is lost, say so and skip); then the final
  message to "@parent" at 09:00 UTC.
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

### 2b. Trades and the order book
| Source | Series | Our coins | History | Grain | Live | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|---|---|
| **Kraken Futures market history** `https://futures.kraken.com/api/history/v3/market/<SYMBOL>/executions` (also `/orders`: every order placed, changed, cancelled; `/price`: every mark price change) | **every execution of the venue's perpetual, with the maker and the taker order (direction, size, type)**: the venue's own flow, and its order book's life (all orders, i.e. the full book can be rebuilt) | 24 of 24 (PF_ contracts; their first fill = the opening dates above) | **PF_XBTUSD from its first fill 2022-03-23 09:23 UTC**; the old inverse PI_XBTUSD from **2021-05-27** (its earlier fills are not served) | tick, paged (1,000 a call, a continuation token) | yes, the same API at once | free, no key | yes: executions are final | first rows read for PF_XBTUSD and PI_XBTUSD (`since` 2014, 2020, 2022); 1,000 executions of 2026-12-16 12:00 read (taker types: IoC 346, Market 329, Limit 324, FillOrKill 1). Kraken's own guide: `https://docs.kraken.com/exchange/guides/general/historical-data.md` |
| Kraken Futures' older endpoint `derivatives/api/v3/history?symbol=...&lastTime=...` | recent fills only | | returns nothing for 2019 to 2025 dates; `marketUnavailable` for PI_XBTUSD | | | | | probed |
| Kraken spot downloadable files (OHLCVT, "time and sales") | spot trades and candles per market | all | each market's start | | | free | yes | named in Kraken's guide (support.kraken.com articles 360047124832, 360047543791); not re-checked (the bot's bars come from them) |
| **Coinbase Exchange API** `api.exchange.coinbase.com/products/<PAIR>/trades` | every spot trade with a side field (Coinbase: the **maker's** side) | 23 of 24 (no TRX, the night before) | BTC-USD trade 1: **2014-12-01** | tick, paged by trade id | yes | free, no key | yes | trade id 1 read |
| Bybit public archive | perpetual trades with the aggressor side | 24 of 24 | 2019-10 / 2021 (2a) | | | | | |
| Gate futures archive `.../futures_usdt/orderbooks/` | **order book**: an hourly file, a full snapshot then changes merged per 100 ms | not checked per coin | delivery contracts from 2023-05 seen in the listing; perpetuals not checked | | | free | yes | bucket listing read; format from Gate's announcement |
| **Tardis.dev free samples** `https://datasets.tardis.dev/v1/<exchange>/<type>/YYYY/MM/01/<SYMBOL>.csv.gz` | trades, book snapshots (25 levels), book changes, derivative tickers (funding, open interest) of 40+ exchanges, **the first day of each month only** without a key; Kraken Futures (`cryptofacilities`) from 2019-03-30, Kraken spot from 2019-06-04 | | 2019 on | tick | no | free for day 1 of each month; **every other day is paid** (2020-02-02: 401) | yes | Binance futures book of 2020-02-01 fetched (339 MB, 200), 2020-02-02 refused (401); `https://api.tardis.dev/v1/exchanges/{kraken,cryptofacilities}` read |
| Binance archive `bookTicker`, `bookDepth` | best bid and ask; depth by percent from the price | | 2023-01 to 2023-05 on (the map) | | | free | yes | listing |
| OKX trade archive | OKX perpetual trades | | 2021-10 (2a) | | | free | yes | |
| cryptohftdata.com | full order book of Kraken Futures and others | 24 of 24 | 2025-06-28 (stage 1) | | | free | | |
**No free order book history before 2023 was found for any exchange**, except Tardis.dev's first day of each month
(a sample, not a series) and the order events of Kraken Futures from 2022-03 (the book can be rebuilt from them; not
tried).

### 2c. On-chain, stablecoins
| Source | Series | Our coins | History | Grain | Live | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|---|---|
| **Blockchair dumps** `https://gz.blockchair.com/<chain>/{blocks,transactions,outputs,...}/` | the chain's own records, one file a day: per block transaction count, fees, volume moved, coin-days destroyed (old coins moving), miner reward | **BTC, BCH, DOGE, ETH, LTC** (and Dash, Zcash) | BTC 2009 (6,500+ daily files), ETH 2015 | a block (about 10 min for BTC) | yes, updated daily (yesterday's file) | free, no key, **10 kB/s and one file at a time** (blocks files are small; transactions files are not practical) | **yes by construction**: blocks do not change; the day's file is final | first 2 KB of `blockchair_bitcoin_blocks_20200101.tsv.gz` read (columns: `transaction_count`, `output_total_usd`, `fee_total`, `cdd_total`, ...); terms on `https://blockchair.com/dumps` |
| Coin Metrics community | stablecoin supply: **USDT from 2014-10-06, USDC from 2018-08-03**, daily | market-wide | 2014-10 | daily | yes, 1 to 2 days late (last value 2026-12-16 on 12-17) | free, no key | mostly (supply follows mints and burns on chain; the vendor may recompute) | catalog read |
| DefiLlama stablecoins `stablecoins.llama.fi/stablecoin/1` | USDT supply by chain | market-wide | 2017-11-29 | daily | yes | free | mostly (the map) | read |
| Coin Metrics community, activity and MVRV | (the map) | | | | | | **revised** (the map) | |
| mempool.space API | BTC hash rate, fees, mining | BTC | the `3y` window answered; longer not checked | | yes | free | yes | one call |
| Glassnode, CryptoQuant, Santiment, Dune, Etherscan | exchange flows, holders, labelled entities | | | | | **key or payment**; Santiment's free tier without a key: the last 12 months minus 30 days only (its own error message, read) | labelled flows are revised as labels grow | probed (Santiment answered with its limits) |
**Point-in-time on-chain data for free:** only the raw chain itself (Blockchair dumps for 5 of our coins; the same
could be computed from a node). Every vendor's derived series (active addresses, MVRV, exchange flows) is recomputed
when its method or its address labels change.

### 2d. Sentiment and news
| Source | Series | History | Live | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|
| alternative.me Fear and Greed | (in use) | 2018-02 | daily | free | unknown | the map |
| CoinMarketCap's Fear and Greed (`api.coinmarketcap.com/data-api/v3/fear-greed/chart`) | a second index | **2023-06-29** only | daily | answers without a key | unknown | read |
| **GDELT 2.0** raw files `data.gdeltproject.org/gdeltv2/masterfilelist.txt` | every news article worldwide, its themes and tone, every 15 minutes | **2015-02-18** | yes, every 15 min | free, no key | yes (files are published every 15 min and kept) | list read. Its query API (`api.gdeltproject.org/api/v2/doc`) allows one request every 5 s and cut our connection; a coin's news count from 2015 means scanning every 15-min file (about 10 MB each): heavy, not tried |
| Wikipedia page views | (the map) | 2015-07 | | | | |
| Santiment social volume | | the last 12 months minus 30 days without a key | | key for more | | read (its own error message) |
| StockTwits | messages | the latest 30 only (older page: none) | | | | probed |
| LunarCrush, CryptoPanic, Messari | | | | 401 or no answer: key | | probed |
| Reddit, Google Trends | | | | refused (403, 400) | | the map |

### 2e. Macro and other markets
| Source | Series | Our coins | History | Live | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|---|
| FRED | (in use: S&P 500, VIX; dollar, rates) | | | | | | the map |
| **CFTC Commitments of Traders** | CME bitcoin futures positions by trader group (legacy report; the "financial futures" report splits leveraged funds and asset managers, not queried) | market reading | **2018-04-10** (CME), Cboe 2017-12 to 2019-04 | weekly, Friday | free | yes at the publication date | queried |
| **Upbit** `api.upbit.com/v1/candles/days?market=KRW-<COIN>` | the coin's price in Korean won (with the won rate from FRED: the "Korean premium", Korean retail demand) | 22 of 24 (not LDO, LTC) | BTC, ETH, XRP from **2017-09/10**; ADA 2018; LINK, DOGE 2021; SOL 2022 | yes, at once | free, no key | yes | first candles read; market list read |
| Bithumb | KRW prices | | not checked beyond the ticker | | free | | one call |
| Coinbase premium | (the map) | | | | | | |
| CBOE VIX history csv | | | | | moved to `cdn-api.cboe.com` (redirect), not fetched | | FRED has it |
| US spot bitcoin ETF flows (Farside, SoSoValue) | daily flows from 2024-01 | | | | refused (403) | | probed |

### 2f. Calendar events known in advance
| Source | Events | History | Access | Point in time | Checked how |
|---|---|---|---|---|---|
| **Kraken Futures instruments** `derivatives/api/v3/instruments` | each contract's opening date (a listing calendar on the venue) | 2022-03 on, **current contracts only** (a delisted contract is not in the list) | free | yes for the dates | read (24 of 24) |
| Kraken spot `0/public/Assets`, each pair's first trade | spot listings | each pair's start | free | yes | the map; Assets answered |
| **Binance announcements** `www.binance.com/bapi/composite/v1/public/cms/article/catalog/list/query?catalogId=48` (listings, 2,322 articles) and `catalogId=161` (delistings); the detail call gives `publishDate` | listings and delistings on the largest exchange, each with its publication time (a listing announced is an event known before it happens) | **2017-10** (page 46: "Binance Lists MTL", published 2017-10-09) | free, no key (the www host answers; Binance's API host refuses: 451) | yes: the publication time is stored; `lastUpdateTime` shows later edits | list paged; one detail read |
| Upbit announcements (Korean listings) | | | refused (403) | | probed |
| Token unlocks | DefiLlama's API (402: paid); tokenomist.ai (page answers; API not checked); CryptoRank (403); DefiLlama's open-source schedules on GitHub (github.com refused here: 403) | | | | probed |
| FOMC meetings | `www.federalreserve.gov/monetarypolicy/fomchistorical<YEAR>.htm`, `fomccalendars.htm` | decades | free | yes (dates set a year ahead) | pages answered |
| US CPI release dates | BLS refused (403); FRED's release calendar did not answer | | | | probed |

### 2g. Volume in more detail
| Source | Series | Our coins | History | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|
| Coin Metrics community `volume_reported_spot_usd_1d` | **the coin's spot volume summed over exchanges** (market-wide activity, not one venue's) | **24 of 24**: BTC 2010, LTC, XRP 2013, DOGE, XLM 2014, ETH 2015, BCH, LINK, TRX, ADA 2017, ATOM, ALGO, DOT 2019, SOL, AVAX, SHIB, CRV, UNI, AAVE, NEAR, FIL, INJ, GRT 2020, LDO 2021-01 | free, no key, daily, 1 to 2 days late | probably revised when exchange coverage changes (not checked) | catalog read |
| CoinGecko free API | prices, volumes | | **the last 365 days only** without a paid key (its error message) | | | probed |
| CoinPaprika history | | | 402: paid | | | probed |

### 2h. The kinds not covered above (asked by "@parent", 00:47)
**Price before Kraken lists a coin.** The bot's bars are Kraken spot's; for coins Kraken listed late, Binance's
archive (spot, USDT pairs; BTC-quoted pairs from 2017 not counted here) starts earlier. First daily bar, our files
(`trading-bot/local_data/kraken_<COIN>USD_1d.csv`, `binance_<COIN>USDT_taker_1d.csv`; dates only, also for the
final coins, as the night before did):
| Coin | Kraken | Binance USDT | Months earlier on Binance |
|---|---|---|---|
| TRX | 2020-03-05 | 2018-06-11 | 21 |
| NEAR | 2022-06-16 | 2020-10-14 | 20 |
| AVAX | 2021-12-21 | 2020-09-22 | 15 |
| INJ | 2021-08-10 | 2020-10-21 | 10 |
| SOL (final) | 2021-06-17 | 2020-08-11 | 10 |
| LINK (final), ALGO, SHIB (final), ADA, DOGE | 2018-09 to 2021-11 | 2018-04 to 2021-05 | 5 to 8 |
| AAVE, CRV, UNI (final) | | | 1 to 2 |
| BTC, ETH, LTC, BCH, XRP, XLM, ATOM, DOT, FIL, GRT, LDO | earlier or the same on Kraken | | 0 |
Price is held together across venues by arbitrage, so it should stand in closely. **Measured** (`price_stand_in.py`,
`price_stand_in.json`; Binance USDT close against the bot's Kraken USD close, daily, from Kraken's first day to
2026-11-30, the 7 non-final coins that gain history; rule fixed before: close when the median gap is below 0.5 % and
the daily return correlation above 0.95):
| Coin | Days | Median gap | 95th percentile gap | Return correlation | Same sign | Close? |
|---|---|---|---|---|---|---|
| TRX | 2,458 | 0.06 % | 0.38 % | 0.997 | 97.5 % | yes |
| NEAR | 1,625 | 0.09 % | 0.45 % | 0.998 | 97.5 % | yes |
| AVAX | 1,802 | 0.08 % | 0.26 % | 0.9995 | 98.8 % | yes |
| INJ | 1,935 | 0.14 % | 0.86 % | 0.992 | 97.1 % | yes |
| ALGO | 2,501 | 0.09 % | 0.45 % | 0.997 | 97.6 % | yes |
| ADA | 2,982 | 0.08 % | 0.71 % | 0.996 | 98.4 % | yes |
| DOGE | 2,535 | 0.07 % | 0.60 % | 0.992 | 97.1 % | yes |
**Close on 7 of 7: Binance's price can extend these coins' bars into the choose years** (TRX by 21 months, NEAR 20,
AVAX 15, INJ 10, ALGO 7, ADA 5, DOGE 5; and the final coins SOL 10, LINK 8, SHIB 7, not measured). Volume and trade
count are each venue's own (the rule) and would not carry.

**Network upgrades (calendar).** Ethereum's: `https://ethereum.org/ethereum-forks.md` (redirects to an agent
markdown page; answered) lists every fork with its block number and a link to its announcement, a known-in-advance
date (e.g. London, block 12,965,000, announced 2021-07-15). For the other chains, no machine-readable free list was
found in one search (not checked further). Halvings and options expiries are fixed by rule (the calendar, the map).

### 2i. Events known in advance, deeper (asked by "@parent", 01:17: they belong to no venue)
| Source | Events | History | Our coins | Stamp | Access | Point in time | Checked how |
|---|---|---|---|---|---|---|---|
| **Binance announcements** | listings 2,322, delistings 455 | 2017-10 | all listed there | `publishDate`, ms UTC; 0 to 25 h before the first trade (13 checked), delistings ~7 days ahead | free (www host) | yes | S (item 5 of stage 3) |
| **KuCoin announcements** `www.kucoin.com/_api/cms/articles?category=listing` | listings, 843 articles (169 pages of 5) | about 2019 (oldest: "Fantom (FTM) Gets Listed on KuCoin") | | `publish_at` and the trading time in the summary ("Trading: 10:00 on June 14, 2023 (UTC)") | free, no key | yes (publication kept) | L (first and last page) |
| OKX announcements API `www.okx.com/api/v5/support/announcements` | listings, delistings | **2025-06** only (5 and 2 pages) | | `pTime`, `businessPTime` (ms) | free | yes | L |
| Bitget announcements API | listings | the latest 10 only | | `cTime` | free | | L |
| Kraken status page `status.kraken.com/api/v2/incidents.json` | incidents (not listings) | the latest 50 (one month) | | | free | | L |
| Kraken's own listings | spot: each pair's first trade; futures: `openingDate` (current contracts) | 2013 on / 2022-03 on | 24 | the trade or opening time (not the announcement) | free | yes | the map; S |
| Kraken's blog, listing page | announcements | | | | a JavaScript page; not read | | probed |
| **Kraken's status page** `status.kraken.com/history.json?page=N` (3 months a page), each event `status.kraken.com/incidents/<code>.json` | **our venue's own notices**: scheduled maintenance, network upgrades and hard forks, token migrations, derivatives platform maintenance, delisting notices; 3,855 events, of which 54 upgrades, forks or migrations (on our coins: ETH 2016, 2017, 2019, 2023, 2024, 2025; BCH 2017, 2018, 2020; ATOM 2019 twice, 2026; FIL 2021 twice), 526 on futures or derivatives (2019 on) | **2016** (the page opened 2015-09) | | **`created_at` = the minute Kraken announced it**, `scheduled_for` = the planned start (BCH hard fork: announced 2018-11-14 18:20, planned 2018-11-15 15:40; ETH Shanghai: announced 2023-04-05 20:21, planned 2023-04-12 21:27; FIL v11: announced 2021-04-12 06:19, planned 22:00) | free, no key | **yes**: both times stored; it is Kraken's notice, which can come later than the project's own announcement (a lower bound of when it was known) | S (all 47 pages; 5 events' details read) |
| **Kraken's derivatives delisting page** `support.kraken.com/articles/7526425887508-derivatives-contracts-trading-suspensions-delistings` | upcoming futures delistings (7 contracts to delist on 2026-12-30 10:00 UTC, page dated 2026-11-30: **a month ahead**) and a table of past delisted contracts with their dates | the past table's start not read to the end | | the page's `datePublished` (a day) and the delisting date; **past announcement dates are not kept** (one living page; the Internet Archive's Wayback host resets the connection from here, its availability API finds no copy) | free | **for the future only** (record each version when it changes); past rows give the delisting date, not when it was known | S |
| Kraken's support centre `support.kraken.com/sitemaps/sitemap.xml` | 1,040 English articles, among them spot delisting notices ("Delisting of Bitcoin SV (BSV) April 2019", "Asset delistings - July 2026", ...) | 2016 on | | `datePublished` (a day) | free | partly (an article can be edited; date kept) | L (sitemap read; one article read) |
| Kraken's blog `blog.kraken.com/sitemaps/sitemap.xml`, `blog.kraken.com/rss.xml` | 418 spot listing posts ("... is available for trading"); futures contracts are not announced one by one (29 futures posts, none per contract) | years of posts | | `datePublished`, **a day only** (00:00) | free | yes to the day | L (sitemap; one post read) |
| DefiLlama unlock schedules | each allocation's unlocks: cliffs and linear streams | from launch to 2030 | 13 of 24 by name | a day | **NOT FREE**: DefiLlama's API plan, **$300/month** (its own 402 answer: "API keys come with the DefiLlama API plan ($300/month)"); the same files are also served without a key from its dataset store, which **"@parent" ruled out (02:47): nothing paid, and never a schedule whose dates are assumed** (its notes: "Exact dates for Seed and Private sales couldn't be found, so we've given them the latest dates", AVAX; "an average of 18 months lock up", NEAR) | **no**: today's version, some dates assumed | S (5 read; rejected) |
| CoinMarketCap token unlocks `api.coinmarketcap.com/data-api/v3/token-unlock/listing` | the next unlock per token | forward only, no past list | | ms | answers without a key | forward only: no history to test on | S (one page) |
| Ethereum upgrades `ethereum.org/ethereum-forks.md` | every fork, block number, announcement link | 2015 on | ETH | the announcement date (blog link) | free | yes | S |
| FOMC meetings | `federalreserve.gov/monetarypolicy/fomchistorical<YEAR>.htm` | decades | market-wide | dates set about a year ahead | free | yes | L |
| **US CPI as known at each date** `alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPIAUCSL&vintage_date=YYYY-MM-DD` | the CPI series as it was published on a date (ALFRED vintages), hence the release dates (a new month appears) | decades | market-wide | daily vintage | free, no key (curl's default client; a browser-like client was cut) | **yes** (vintages are point in time by design) | S (vintage 2020-01-15 ends at 2019-12, released 2020-01-14) |

## Stage 3. Quality: does a stand-in measure the market we trade? (2026-12-18 00:00 to 00:15 UTC)
The night before found that funding carries across venues (Binance against Kraken: good on 14 of 24 coins) and
that a day's buying against selling does not (Binance spot against the Kraken perpetual: median correlation 0.10).
Two of tonight's long-history sources were measured the same way, with the night before's rule fixed before
computing (poor stand-in: correlation below 0.3 or the same sign or lean on less than 60 %), on the 19 non-final
coins (the five final coins never read). Scripts and outputs: `runs/night_20261218/data_sources/`.

**1. Gate's funding against Kraken's own** (`funding_stand_ins.py`, `funding_stand_ins.json`; 2025-12-10 to
2026-11-30, 1,060 to 2,229 periods per coin; Gate settles every 8 h, ADA and AVAX every hour in part):
| | Gate | Binance (the night before, same coins) |
|---|---|---|
| Poor stand-in | **12 of 19** (AAVE, ADA, ALGO, AVAX, BCH, CRV, DOT, FIL, GRT, LDO, LTC, NEAR) | 9 of 19 (AAVE, ALGO, CRV, FIL, GRT, INJ, LDO, LTC, NEAR) |
| Good on both | ATOM, BTC, DOGE, ETH, TRX, XRP (and INJ on Gate only) | |
| Correlation, BTC / ETH | 0.47 / 0.39 | 0.53 / 0.48 |
Gate is a worse stand-in than Binance and adds only two months of history before Binance's (2019-11 against
2020-01, with holes in 2019-12 and 2020-12). **Binance stays the funding stand-in.** A level difference shows on both:
Kraken's mean funding is negative on 15 of 19 coins while Gate's and Binance's are mostly positive (DOT: Kraken -0.69
bp per 8 h, Gate -0.02); the correlation, not the level, carries across.

**2. Binance's USD-M perpetual buy share against the Kraken perpetual's** (`perp_flow_stand_in.py`,
`perp_flow_stand_in.json`; daily, 2022-03-23 to 2026-11-30, 1,334 to 1,714 days per coin; Binance's daily perpetual
bars carry the taker-buy volume from 2020-01 for BTC, ETH, BCH, LTC, XRP, TRX, ADA, ATOM, mostly 2020 for the others):
| | Correlation of the daily shares | Of their day-to-day changes | Same lean | Stand-in |
|---|---|---|---|---|
| BTC | 0.43 | 0.42 | 68 % | good |
| ETH | 0.46 | 0.43 | 70 % | good |
| The 17 others | 0.10 (GRT) to 0.25 (AVAX); **median of all 19: 0.175** | 0.09 to 0.25 | 57 % to 70 % | **poor** (17 of 19) |
Perpetual against perpetual agrees more than spot against perpetual (0.175 against 0.10), but only on BTC and ETH
enough to stand in. **Finding: a day's aggressor share is mostly local to its venue (each exchange's own traders);
for the altcoins no other venue's history stands in for Kraken's.** For flow ideas, the history that measures our
market starts when the market does (2022-03, Kraken Futures' analytics and its market history API), or 2021-05 for
the old inverse BTC contract.

**3. Bitfinex's margin positions against Kraken's own positioning** (`bitfinex_positions.py`,
`bitfinex_positions.json`; 2023-05-31 to 2026-12-17, 1,298 days, the 12 non-final coins Bitfinex covers; Bitfinex:
long share of position SIZE in coins, each day's last hourly value; Kraken: share of ACCOUNTS long, analytics
`long-short-info`; rule fixed before: poor when the daily changes correlate below 0.3 or share their sign on less than
60 % of days):
| | Correlation of daily changes | Same sign of changes | Mean long share, Bitfinex / Kraken |
|---|---|---|---|
| BTC | -0.01 | 49 % | 0.99 / 0.68 |
| ETH | -0.02 | 49 % | 0.97 / 0.72 |
| All 12 | -0.08 (XRP) to 0.09 (FIL) | 49 % to 53 % | |
**Poor on 12 of 12: Bitfinex's margin crowd (nearly all long, a few large accounts) moves unrelated to Kraken's
perpetual traders.** The two measures differ (size against accounts; Kraken gives no size split), so this says
"not the same crowd", not that Bitfinex carries no information. As a reading of our market it does not stand in;
as an idea of its own (a large, slow crowd), it stays a free series from 2016, live, to test like any other.

**4. Deribit's hourly funding against Kraken's own** (`deribit_funding.py`, `deribit_funding.json`; 8-hour sums,
2025-12-10 to 2026-11-30, 1,072 periods; Deribit's `interest_1h` restamped at its hour's start like Kraken's; the
same rule):
| Coin | Signs agree | Correlation (8 h) | Daily | Binance, the night before (8 h) | Stand-in |
|---|---|---|---|---|---|
| BTC | 75 % | 0.44 | 0.51 | 0.53 | good |
| ETH | 75 % | 0.52 | 0.60 | 0.48 | good |
Deribit's BTC and ETH funding is public from **2019-04-30** (both, bisection), against 2020-01 for Binance's archive:
**it extends the funding stand-in of BTC and ETH by 8 months into the choose years**, as good as Binance's.

**5. Binance's listing and delisting announcements, sampled (asked by "@parent", 00:47)** (fetched 00:50 to 00:55;
lists in the session's scratch, not committed):
- The lists: `catalogId=48` (new listings) has **2,322** articles, `catalogId=161` (delistings) **455**, each with an
  `id`, a `code` and a title, newest first, 50 a page (all pages fetched: 47 and 10 calls).
- The detail call (`.../cms/article/detail/query?articleCode=<code>`) gives `publishDate`: **a Unix time in
  milliseconds, UTC**, and `lastUpdateTime` (empty on the 18 sampled: no later edit recorded). The body holds the
  trading start when the article states one (e.g. LDO: "2022-05-09 11:00 (UTC)").
- The sample: the oldest listing article of each of 17 non-final coins whose name is in a title (one delisting:
  CRV's coin-margined perpetual, published 2022-06-23 03:00, delisting on 2022-06-30 09:00: **7 days ahead**).
- **Is the publish time the time it became known?** Checked against each coin's first hourly bar on Binance spot
  (Binance's archive): the announcement comes **0 to 25 hours before trading** (hours ahead: XRP -0.9, TRX 0.3, AVAX
  0.4, NEAR 1.6, GRT 2.2, LDO 4.0, DOGE 4.8, FIL 5.8, DOT 9.5, ADA 11.6, ATOM 19.3, ALGO 21.4, CRV 25.5; LDO's stated
  start 11:00 = its first bar). Never days later, so the stamp is not a later re-dating; "Binance Lists X" titles
  (2017) are published as trading opens (XRP's first bar starts the hour before its publish minute).
- **What it means:** a listing is known a few hours ahead (for hourly bars: usable after the publish time; for daily
  bars: mostly the same day as trading); a delisting is known about a week ahead. Binance's listings matter for every
  venue's price, not only Binance's. A strategy reads an event from its `publishDate` on, never from the trading
  start.
- Live: the same list, polled; the `www.binance.com` host answers from here (Binance's API host refuses: 451); from
  the live host, unknown.

**6. Basis and open interest across venues, a test of the rule below written before computing**
(`cross_venue_oi_basis.py`, `cross_venue_oi_basis.json`; Bitfinex's perpetual against Kraken's, daily, 2026-01-01 to
2026-11-30, 334 days, the 7 non-final coins with a Bitfinex perpetual before 2022; predictions in the script and the
json: basis carries, open interest change does not):
| Coin | Basis: correlation | Basis: change correlation | Basis: same sign | OI change: correlation | OI change: same sign |
|---|---|---|---|---|---|
| BTC | **0.10** | 0.12 | 71 % | -0.00 | 55 % |
| ETH | 0.48 | 0.29 | 79 % | 0.13 | 49 % |
| LTC | 0.59 | 0.32 | 71 % | 0.06 | 48 % |
| DOT | 0.62 | 0.39 | 69 % | 0.07 | 51 % |
| XRP | 0.66 | 0.53 | 73 % | 0.07 | 55 % |
| ADA | 0.47 | 0.46 | 70 % | 0.12 | 53 % |
| DOGE | 0.38 | 0.27 | 72 % | -0.06 | 50 % |
Basis carries on 6 of 7 (as predicted); the exception, BTC, is the most tightly arbitraged market, where the basis
barely moves and each venue's index and mark formulas make most of what is left (a reading, not measured). Open
interest change carries on 0 of 7 (as predicted): each venue's positions open and close on their own.
(Kraken spot's flow against the perpetual's, started here, was stopped at 01:17: session C had measured it, 120
random hours each, BTC 0.35, ETH 0.20, XRP 0.11, ADA 0.00, and the average trade size, poor on 19 of 19, while the
level of activity agrees, 0.46 to 0.87; "@parent", 01:17. Its script was removed.)

**7. How fresh Binance's archive is (the live question for every Binance stand-in; checked 01:30 UTC)**: the daily
files of 2026-12-17 were not there yet (404: spot and perpetual bars, perpetual metrics); those of 2026-12-16 were
stamped `Last-Modified: 17 Dec 2026 09:48 GMT`, **about 10 hours after the day ended**. The funding archive is
**monthly only** (no daily funding folder; November's file stamped 1 Dec 08:09). So a Binance stand-in serves history
only; live, the bot reads the venue's own series (Kraken), or Binance's API from the live host (refused here, 451).

**8. Are Coin Metrics' free values rewritten after publication?** (`coinmetrics_revisions.py`,
`coinmetrics_revisions.json`; the same 45 days of BTC, ETH, LTC and USDT values fetched at 00:49 and 05:48 UTC:
active addresses, transactions, MVRV, supply, exchange inflow, reported spot volume)
- **In 5 hours, nothing was rewritten**: 0 of 1,069 values changed except one (reported spot volume of 2026-12-17,
  by 1 part in 100 million); 17 values were filled in for the newest day.
- The exchange inflow carries a status: **every value of the 45 days is `flash`** (preliminary), with a
  `status-time` about 26 hours after the day starts (ETH, day 2026-12-16: 2026-12-17 01:54 UTC). None reached
  "reviewed" within 45 days, so the free tier publishes preliminary values that its paid tier may later replace.
- Coin Metrics publishes no revision policy (no document found); a status note of 2026-09-17 says daily network
  metrics from 2026-05-20 on were "corrected" and can be "backfilled", and an outside report (cryptodaily.co.uk,
  2026-09) says 19 months of ETF wallet data were revised without before-and-after values. Its point-in-time flow
  series exist in its paid tier only (the free catalog has none).
- **Reading:** short-term, the values are stable once published (a day's value is known about 26 hours after the
  day starts); long-term, the vendor corrects history without keeping the old versions. So for a backtest: read a
  day's value one day late at least, and treat the history as "revised" (the map's rating stands) unless every
  value is recorded as fetched from now on.

### The general rule: what tells in advance whether a series carries across venues (asked by "@parent")
**A series carries from one venue to another when a trader earns money if the two venues disagree on it; it does
not when it counts what one venue's own participants do or hold.** Arbitrage ties the first kind together; nothing
ties the second, so it is local to its venue's crowd.
| Series | A trade profits from a gap? | Measured | Carries? |
|---|---|---|---|
| The price itself | yes (buy cheap, sell dear) | Coinbase against Kraken, median gap 0.075 % (session C) | **yes** |
| Funding | yes (hold the perpetual where it pays, hedge where it costs) | Binance good on 10 of 19, Deribit 2 of 2, Gate 7 of 19 (correlation 0.4 to 0.85) | **yes, partly**: the changes carry, the level does not (Kraken's mean is negative on 15 of 19 coins, the others' mostly positive: each venue's formula) |
| Basis (perpetual over index) | yes (cash and carry) | Bitfinex good on 6 of 7 (0.38 to 0.66) | **yes, partly** (BTC 0.10) |
| Level of activity (volume) | no, but news moves every venue at once | session C: 0.46 to 0.87 | **partly**, through common shocks |
| Buying against selling (aggressor share) | no | Binance spot 0.10, Binance perpetual median 0.175 (17 of 19 poor), Kraken spot 0.00 to 0.35 (C) | **no** (BTC, ETH partly: 0.35 to 0.46) |
| Average trade size | no | session C: poor on 19 of 19 | **no** |
| Positioning (who is long) | no | Bitfinex against Kraken: -0.08 to 0.09, 12 of 12 poor | **no** |
| Open interest change | no | Bitfinex against Kraken: -0.06 to 0.13, 7 of 7 poor | **no** |
Not measured, predicted by the rule: implied volatility across option venues **carries** (options are arbitraged
against each other and against realised moves); liquidations **do not** in amount (each venue's leverage), though
the big days coincide (common price shocks); order-book depth **does not**.
Series that belong to no venue (on-chain records, news and sentiment, macro, calendar events: listings, delistings,
unlocks, upgrades) do not have the question at all: one source is the truth for everyone.

**How to use it before fetching:** (1) ask the question of the table: is there a trade that profits from the gap?
If not, only the venue's own history measures our market, and that history starts when Kraken's perpetuals did
(2022-03), so an idea on it cannot be chosen on 2016-2021. (2) If yes, still measure the stand-in on the overlap
with Kraken's own before a long fetch: two months of daily values (about 60 days) separate 0.1 from 0.5 (with 60
days a correlation is known to about +/- 0.25), and Kraken's own recent values exist for every derivatives series.
**The consequence for the data work:** long free history can serve for arbitraged series (price before Kraken's
listing, funding, basis) and for venue-free ones (on-chain, sentiment, macro, events); for venue-local ones (flow,
trade size, positioning, open interest, liquidations, the book) the history is Kraken's own from 2022-03, and a
strategy on them must be chosen on fewer years (for instance 2022-2024, checked on 2025-2026) or wait.

## Stage 4. The result (2026-12-18 00:20 UTC; extended below if later checks change it)

### One table: the free sources checked tonight (and the night before's, where they stay the first choice)
"Choose years" = values in 2016-2021 on our coins. "PIT" = point in time (a past value is what was known then).
Checked: **S** sampled (values read), **L** listed or probed (dates, counts), **R** read (documentation only),
**X** refused from here.
| Source | Kind | Series | Our coins | History from | Choose years? | Grain | Live (delay) | Access | Terms | PIT | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kraken Futures `historicalfundingrates` | derivatives | funding | 24 | rolling 12 months (2025-12-17 on) | no | 1 h | yes, at once | free | Kraken's | yes | S |
| Kraken Futures analytics | derivatives, trades | open interest, buy/sell volume, liquidations, basis, long/short, book depth | 24 | 2022-03 to 2023-05 (5 coins 2020-02 on the old inverse) | 5 coins, poor stand-in | 1 h | yes, at once | free | Kraken's | yes | S (the map; tonight's hour matched cryptohftdata) |
| **Kraken Futures market history API** | trades, order book | every execution (maker, taker, type) and every order event of the venue | 24 | **2022-03-23** (PF_); 2021-05-27 (PI_XBTUSD) | no | tick | yes, at once | free | Kraken's | yes | S |
| Kraken Futures instruments | calendar | contracts' opening dates | 24 | 2022-03 | no | | yes | free | | yes (current contracts only) | S |
| Kraken Futures charts | derivatives | trade, mark, index candles (basis) | 24 | 2020-02 (PI_ trades), 2021-07 (mark, index), 2022-03 (PF_) | partly, 5 coins | 1 m to 1 d | yes | free | | yes | S |
| Kraken spot `Trades`, OHLCVT files | trades, volume | trades with side; bars with count | 24 | each pair's start (BTC 2013) | **yes** | tick | yes | free | | yes | S (the map) |
| **Binance spot archive, price** | price | daily to 1 m bars | 24 | 5 to 21 months before Kraken on 10 coins | **yes** | | the archive next day | free | | yes | S (measured: close stand-in on 7 of 7, median gap 0.06-0.14 %) |
| **cryptohftdata.com** | trades, order book, derivatives | Kraken Futures trades, full book, funding, mark/index, OI, liquidations; 8 other exchanges | 24 | **2025-06-28** | no | tick, hourly files | **no** (a file 1 min after each hour) | free, 60 files/min without a key | internal use; no redistribution | yes as recorded; corrections overwrite files | S |
| Binance archive `data.binance.vision` | derivatives, trades, volume | funding (2020-01), premium index, metrics (OI 2020-09/2021-12), perpetual and spot bars with taker buy volume, trades | 24 | 2017-08 (spot), 2020-01 (perpetual) | **yes** | 1 m to 8 h | the archive: next day; Binance's API: refused here (451), from the live host unknown | free | | yes | S (the map; tonight's perpetual bars) |
| Binance archive, options | derivatives | BVOL index, options summary | BTC, ETH | 2023-05/06 | no | | | free | | yes | L |
| **Bybit archive** `public.bybit.com` | trades | perpetual trades with the aggressor side | 24 | 2019-10 (inverse BTC, XRP), 2020-03 (BTCUSDT), median 2021 | partly (2020-2021 on most) | tick, daily files | next day; Bybit's API refused here (403) | free | | yes | S |
| **Gate archive** `download.gatedata.org` | derivatives, trades, order book | funding, mark price, trades, hourly order book | 22 from 2021-01 (INJ, LDO, SHIB later) | 2019-11 (BTC, ETH; holes 2019-12, 2020-12) | partly | 8 h funding; tick | Gate's API answers | free | | yes | S (funding measured: poor on 12 of 19) |
| OKX archive and API | trades, derivatives | perpetual trades; funding (API: 3 months) | | trades 2021-10 | no | | yes | free | | yes | L |
| **Bitfinex API** | derivatives, sentiment | perpetuals: price, spot, mark, funding, OI per minute | 22 | 2019-08 (BTC, ETH), most 2021 | partly | 1 m | yes, at once | free | | yes | S |
| **Bitfinex API** `stats1 pos.size` | derivatives (positioning) | margin longs and shorts open | 17 (not AAVE, ATOM, CRV, GRT, INJ, LDO, NEAR) | **2016-11** (BTC, ETH, LTC), 2017-08 (BCH, XRP), 2019-2021 others | **yes** | 1 m | yes, at once | free | | yes | S |
| **Bitfinex API** lending candles `fUSD`, `fBTC` | derivatives (leverage demand) | the rate to borrow dollars or BTC for margin | market-wide | **2016-07** | **yes** | 1 m to 1 d | yes | free | | yes | S |
| Deribit API | derivatives | perpetual funding (hourly; a good stand-in for Kraken's on BTC and ETH, measured); DVOL (the map); option trades with implied volatility | BTC, ETH | funding 2019-04-30 (both); options trades 2024-11-21 only | partly | 1 h | yes, at once | free | | yes | S |
| KuCoin futures API | derivatives | funding | BTC checked | 2020-09 answered | partly | 8 h | yes | free | | yes | L |
| dYdX v4 indexer | derivatives | funding | | 2023 (v4) | no | 1 h | yes | free | | yes | L (answered) |
| Hyperliquid | derivatives | funding | 23 | 2023-05 | no | 1 h | yes | free | | yes | the map |
| **CFTC Commitments of Traders** | derivatives, macro | CME bitcoin futures positions by trader group | market-wide | 2018-04 (CME), 2017-12 (Cboe) | **yes** | weekly (published Friday) | yes, Friday | free | public | yes at publication | S |
| Tardis.dev | trades, order book, derivatives | 40+ exchanges, Kraken Futures from 2019-03 | | 2019 | **first day of each month only** for free | tick | | other days paid | | yes | S |
| Coinbase Exchange API | trades, other markets | spot trades (maker side), candles | 23 | 2014-12 (BTC) | **yes** | tick | yes | free | | yes | S |
| Upbit API | other markets | Korean won prices (the "Korean premium") | 22 | 2017-09 (BTC, ETH, XRP), others later | partly | 1 m to 1 d | yes | free | | yes | S |
| Coin Metrics community | on-chain, volume, stablecoins | activity, MVRV (16 coins); spot volume over exchanges (24); USDT supply (2014-10), USDC (2018-08) | 16 to 24 | 2010 to 2021 | **yes** | daily | a day's value ~26 h after it starts | free, no key | non-commercial (the map) | **no** long-term (corrections overwrite history; values are `flash`), yes short-term (0 of 1,069 changed in 5 h) | S (two snapshots) |
| **Blockchair dumps** | on-chain | raw blocks and transactions | BTC, BCH, DOGE, ETH, LTC | 2009 (BTC), 2015 (ETH) | **yes** | per block, daily files | daily | free, 10 kB/s | | **yes** (raw chain) | S |
| DefiLlama | on-chain, stablecoins | TVL (revised); stablecoin supply by chain | market-wide | 2017-11 (USDT) | yes | daily | yes | free; unlocks paid (402) | | mostly (stablecoins) | S |
| alternative.me Fear and Greed | sentiment | index | market-wide | 2018-02 | yes | daily | yes | free | | unknown | the map (in use) |
| CoinMarketCap Fear and Greed | sentiment | index | market-wide | 2023-06 | no | daily | yes | free | | unknown | S |
| GDELT 2.0 | sentiment and news | world news, themes, tone | | 2015-02 | **yes** | 15 min | yes | free; query API one call / 5 s | | yes | L (file list) |
| Wikipedia page views | sentiment | attention | 21 | 2015-07 | yes | daily | next day | free | | yes | the map |
| FRED | macro | S&P 500, VIX, dollar, rates, won rate | market-wide | decades (S&P 10 years) | yes | daily | next day | free | | yes (closes) | the map (in use) |
| **Binance announcements** (www host) | calendar events | listings (2,322 articles) and delistings (455), each with its publication time (ms, UTC) | | **2017-10** | **yes** | event | yes (poll) | free | | yes: 0 to 25 h before the first trade on 13 sampled listings; delistings 7 days ahead | S |
| **Kraken's status page** (history and incident details) | calendar events | our venue's scheduled events: network upgrades, forks, migrations, delisting notices, futures maintenance (3,855 events) | 24 (by name) | **2016** | **yes** | event | yes (poll its API) | free | | **yes**: announced and planned times stored | S |
| KuCoin announcements | calendar events | listings (843) | | about 2019 | partly | event | yes | free | | yes | L |
| DefiLlama unlock schedules | calendar events | unlocks | 13 | launch on | | | | **paid, $300/month** (also served from a dataset store; ruled out) | | **no** (some dates assumed) | S |
| Federal Reserve | calendar events | FOMC meeting dates | | decades | yes | | | free | | yes | L |
| Santiment (no key) | sentiment, on-chain | social volume etc. | | the last 12 months minus 30 days | no | | | key for more | | | S (its limits) |
| Glassnode, CryptoQuant, Coinglass, Coinalyze, CryptoCompare, Messari, LunarCrush, CryptoPanic | all kinds | | | | | | | **key or payment** | | | X / L |
| BitMEX (API and `public.bitmex.com`), Binance API, Bybit API, Reddit, Google Trends, BLS, Farside, SoSoValue, Upbit notices, github.com | | | | | | | | **refused from here** | | | X |

### For each kind: the first source to use, and why
| Kind | First source | Why | Then |
|---|---|---|---|
| **Funding** | **Kraken's own** for the check years and live; **Binance's archive** for 2020-2021 (already in our files) | the venue's own is exact and live; Binance is the best measured stand-in (good on 10 of 19 non-final coins; Gate is worse: 12 poor; cryptohftdata only adds 2025-06 to 2025-12) | ask the operator to copy his Kraken export (from 2022-03, the night before's item) to replace the stand-in where it is poor; for BTC and ETH, **Deribit from 2019-04-30** (measured: as good a stand-in as Binance, correlation 0.44 and 0.52); for 2016 to early 2019, **none free** (BitMEX refused here) |
| **Open interest, liquidations** | **Kraken Futures analytics** (in use) | the venue's own, live, point in time; nothing free measures our market before 2022-03 | before 2022: Binance metrics (OI, 2020-09 BTC / 2021-12 most) as a stand-in, not measured; liquidations: **no free history before 2022** that is usable (BitMEX refused; Binance's snapshots 2023-2024 only) |
| **Leverage and positioning before 2022** | **Bitfinex margin positions (2016-11) and lending rates (2016-07)**, as series of their own, not as a reading of our market | the only free positioning series reaching the choose years, point in time, live at once, no key; **measured: its daily changes are unrelated to Kraken's long/short accounts (correlation -0.08 to 0.09, 12 of 12 coins poor)**, so an idea on it bets on Bitfinex's crowd, not on Kraken's | **CFTC** weekly (2018) as a second, market-wide; Kraken's own long/short (2023-05) for the check years |
| **Basis (perpetual against index)** | Kraken Futures charts (mark and index, 2021-07 on PI_, 2022-03 on PF_) | the venue's own | Binance premium index (2020) as a stand-in, not measured |
| **Implied volatility** | **Deribit DVOL** (in use, BTC from 2021-03) | the market's reference, free, live | nothing free before 2021-03 (Deribit's option trades are served from 2024-11 only); altcoins: DVOL for SOL only (2022-05 on); Deribit lists options on AVAX, TRX, XRP, SOL today, with no free history |
| **Buying against selling (flow)** | **Kraken's own**: the perpetual's analytics (2022-03), its market history API (every execution, 2022-03; inverse BTC 2021-05); Kraken **spot** trades with side for the choose years | measured tonight: another venue's flow does not stand in (Binance perpetual: poor on 17 of 19; Binance spot: 0.10 the night before); Kraken spot is the same venue's traders, from each pair's start | measure Kraken spot's daily buy share against the Kraken perpetual's (not done: needs the spot trade fetch, about 135 hours for 24 coins, the map) |
| **Order book** | Kraken Futures analytics depth (2023-05) and the market history order events (2022-03, rebuild not tried) | the venue's own | cryptohftdata's full book from 2025-06; **no free order book history before 2023** (Tardis: first day of each month only) |
| **On-chain** | **Blockchair dumps** for BTC, ETH, LTC, BCH, DOGE (raw blocks) | the only free point-in-time on-chain history; daily, no key | Coin Metrics community for the other coins, with the revision noted (recomputed history) |
| **Stablecoins** | **Coin Metrics community** USDT supply (2014-10), USDC (2018-08); DefiLlama by chain (2017-11) | free, daily, long; supply follows the chain | |
| **Sentiment and news** | alternative.me (in use); **GDELT** for news volume and tone from 2015 | GDELT is the only free news history reaching 2016, point in time | GDELT needs a heavy scan (every 15-min file, ~10 MB); Wikipedia views (the map) as the light attention series |
| **Macro and other markets** | FRED (in use); **Upbit** for the Korean premium (2017-09); Coinbase (2014-12); **CFTC** (2018) | free, long, live | |
| **Calendar events known in advance** | **Kraken's status page** (our venue: upgrades, forks, migrations, delisting notices, futures maintenance, each with the minute it was announced, 2016 on); **Binance's announcements** (listings and delistings with publish time, 2017-10 on); KuCoin's (2019 on); Kraken's futures delisting page (a month ahead, from now on: record its versions); Ethereum's own fork list; FOMC dates; **CPI from ALFRED vintages** | free and stamped at publication | **token unlocks: none free and clean** (DefiLlama: paid, $300/month, some dates assumed; CoinMarketCap: the next unlock only); upgrades of other chains: no project-published dated list found (github.com is refused here); Kraken's futures listings are not announced one by one (the opening date in the instruments list is the only record) |
| **Price before Kraken lists a coin** | **Binance's spot archive** | measured: median gap 0.06 to 0.14 %, return correlation 0.99 on 7 of 7 non-final coins; gives 5 to 21 more months in the choose years on 10 coins | price only; volume stays Kraken's |
| **Volume in detail** | Kraken's own (count in the bars, in use); Coin Metrics' **spot volume over exchanges** (24 coins, 2010-2021 starts) | the market-wide volume of every coin, free | revision not checked |

### What is not available for free (as checked from here)
- Any derivatives series of **our market** (Kraken's linear perpetuals) before **2022-03-22**: the market did not exist.
- Funding history from 2016 to 2019 (BitMEX's is the only one; refused here).
- Liquidations before 2022 (BitMEX's feed; refused here).
- Order book history before 2023, except Tardis.dev's first day of each month.
- Implied volatility before 2021-03 (Deribit DVOL), option trades before 2024-11.
- Point-in-time exchange flows and holder metrics (Glassnode, CryptoQuant: paid; free vendors recompute).
- Social media history (Reddit, X); search interest (Google Trends).
- Token unlock calendars with dates as announced: none free. DefiLlama's would give each allocation's cliffs and streams for 13 of our coins from launch, for **$300/month** (its API plan), and some of its dates are assumed (ruled out by "@parent", 02:47).
