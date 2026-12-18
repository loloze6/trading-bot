# Data map: every kind of data a strategy could read, really checked

(Shared definition. **Status: written 2026-12-17 (night session 4, `runs/NIGHT_20261217_DATA_MAP_RUN.md`), for the
operator's reading.** Asked by the operator: "Card created of course with all finding and cartography around data we
could seek - with historical and live check, update frequency, coin (if relevant)". It extends `information.md` (what a
strategy can read today) to what it could read, source by source; the kinds are `idea_category.md`'s, question 1.)

## Business objective, one question
**Which data beyond a coin's own price, volume and the calendar could a strategy read, with what history, on which
coins, and can the live bot have it when it decides, so that the research can test kinds of idea it never could?**
Why: 1,474 ideas tested, all on one coin's price, volume and the calendar (`idea_category.md`, B21); the kinds of
return the portfolio lacks (carry, flow and liquidity, relative value, volatility) need other information.

## What a series is (the business definition, before any field)
**A series is one measured quantity about the market, published by one source at a regular step, that a strategy
could read at a bar's close.** It is usable for trading only when four facts hold, each checked on the source itself:
1. **History:** the source gives past values far enough back to choose a strategy on some years and judge it on
   others (`data_use.md`: choose 2016-2021, check 2022 onward), on the coins the bot trades.
2. **Live:** the live bot can fetch the same series when it decides (each hour, a few seconds after the close), from
   a host it can reach, without a key it does not have.
3. **Point in time:** a past value is what was known at its time, not rewritten later (a revised history leaks: the
   strategy would read a correction nobody had then). The time a value becomes known is stated (`information.md`).
4. **Same as live:** the history is the series the live bot will read (the venue's own), or a stand-in whose
   difference is measured.

## The fields of a row
| Field | What it says | For | Without it |
|---|---|---|---|
| Kind | `idea_category.md` question 1 | the kinds of idea it opens | a new source looks new while it is the same kind |
| Series, in plain words; ideas it opens | what is measured; the sources of return (question 2) a strategy could bet on | step 1's brief and step 2's ideas | data fetched for no idea |
| Source | first the live venue (Kraken Futures, Kraken spot), then free public sources; key or payment | the fetch tool | a series nobody can fetch again |
| History on the 24 live coins | coins with values, first date (earliest, median, latest over the coins), step, holes | whether a run can choose and check on it | a series with two years tested as if it had ten |
| Live | whether the live bot can have it at decision time, its delay and step | whether a found strategy can trade | a strategy that can only be backtested |
| Point in time | whether history is what was known then | the no-lookahead rule | a leak through revised history |
| In the repository | files, fetchers, recorder | what is already done | a second copy of a tool |
| State | usable now / usable after a build (which) / history too short (how long to wait) / not reachable (why) | the ranking | |

## How it was checked (2026-12-17, 00:15 to 00:45 UTC)
Every row was asked of the source itself, on the 24 coins of the live portfolio
(`trading-bot/portfolios/v8_24coins/portfolio.json`): `runs/night_20261217/data_map/check_sources.py` writes
`checks.csv` (527 rows: series x coin, first and last date, step, count, holes, longest hole). For the five final
coins (XLM, SOL, UNI, LINK, SHIB) only dates and counts were read, never a value. The live checks: the same endpoints
at 00:16 UTC (Kraken Futures' ticker against its published history) and again every 30 minutes for the point-in-time
check (`NIGHT_20261217_DATA_MAP_RUN.md`, stage A). No key was used; the hosts that refused are listed at the end.

## The map
Dates are first dates found; "24: 2020-01 / 2020-07 / 2022-09" = 24 coins have it, the earliest coin from 2020-01,
the median coin from 2020-07, the latest from 2022-09. Holes: missing steps between first and last.

| Kind | Series, in plain words → ideas it opens | Source (key?) | History on the 24 live coins | Live | Point in time | In the repository | State |
|---|---|---|---|---|---|---|---|
| **derivatives** | **Funding rate**: what longs pay shorts (or the reverse) each hour to hold the perpetual; high when the crowd is long → carry, crowding reversal | **Kraken Futures** `historicalfundingrates` (no key) | 24: from **2025-12-10** only (the API keeps a rolling 12 months; on 2026-12-02 it started 2025-11-26), hourly, 3 holes of 2 h | **yes**: ticker `relativeFundingRate` = the published rate of the current hour (checked 00:16); hourly, at once | yes: a settled payment, never revised | `live_preparation/funding/data/kraken/` (25 portfolio coins, 2025-11-26 to 2026-12-02); `FundingRateFetcher` (ccxt, `krakenfutures`) | **usable now (2026-12-17, stage D)**: feed `funding_rate` on the Kraken venue, `local_data/krakenfutures_<SYMBOL>_funding_1h.csv`, 48 coins, Kraken's own from 2025-12-10 and Binance's before (below); **a bar reads the funding paid over it** (one rule for a rate that accrues, any bar size: the rates in force during [T, T + bar) summed, each weighted by its hours there; a rate stamped at the close counts in the next bar; an hour's rate on 1h bars, unchanged; the day's funding on 1d bars, where before 2026-12-17 07:30 a bar carried only the day's last hourly rate: found by the funding run); live: not yet (the live bot reads no feed) |
| derivatives | Funding rate, the same on Binance USD-M (a stand-in for history) | Binance archive `data.binance.vision` (no key; Binance's API refuses this location, 451) | 24: 2020-01 / 2020-07 / 2022-09, every 8 h, 0 missing months | not from here (API 451); the archive appears the next day | yes | `live_preparation/funding/data/binance/` (25 coins, to 2026-11-30); `local_data/{AVAX,SOL}USDT_funding_8h.csv` (2023-11-27 to 2025-10-28) | **usable now** as the history before Kraken's own, in the same files (per hour) |
| derivatives | Funding rate on Hyperliquid (a third venue) | Hyperliquid `info` (no key) | 23 (not GRT): from 2023-05 to 2024-12, hourly | yes, hourly | yes | none | history short (from 2023) |
| derivatives | Funding rate on Kraken before 2025-12: the operator's bulk export | Kraken "export funding rates" (account UI) | from 2022-03-22, hourly, 480 contracts (README §2.2) | | yes | `local_data/Kraken_funding_rates/` on the operator's Windows machine only (436 MB, not in git) | **would extend Kraken's own history to 2022-03** if copied |
| derivatives | **Basis**: how far the perpetual's price sits above the index (spot) → carry, crowding | Kraken Futures analytics `future-basis` (no key) | 24: 2021-07 (PI_ contracts) / 2022-03 / 2023-05, daily and hourly, 0 holes | yes: hourly buckets, at once (the current bucket fills until its close) | yes: closed buckets unchanged across snapshots 30 minutes apart (checked) | none | usable after a build (a fetcher); history from 2022; left out tonight: rounded to 0.01 %, and funding carries it |
| derivatives | Basis on Binance (premium index bars) | Binance archive | 24: 2020-01 / 2020-07 / 2022-09, hourly bars | not from here | yes | none | usable after a build; a stand-in |
| derivatives | **Open interest**: the number of contracts open → crowding, leverage build-up before a squeeze | Kraken Futures analytics `open-interest` | 24: 2023-03 / 2023-03 / 2023-05, hourly, 0 holes | yes, hourly | yes: closed buckets unchanged (checked) | none | **usable now (2026-12-17, series 3)**, daily: feed `open_interest`, component `OpenInterestChangeComponent`; history from 2023-03 (all in the check half) |
| derivatives | Open interest, long/short account ratios, taker buy/sell ratio, every 5 minutes | Binance archive `metrics` | 24: 2020-09 (BTC) / 2021-12 / 2022-09, daily files, 3 missing days | not from here | yes | none | usable after a build; mostly from 2021-12 |
| derivatives | **Liquidations**: positions closed by force → forced flow, reversal after a cascade | Kraken Futures analytics `liquidation-volume` | 24: **2020-02 (BTC, ETH, LTC, XRP, BCH: the old inverse contracts)** / 2022-03 / 2023-05, hourly, 0 holes | yes, hourly | yes: closed buckets unchanged (checked) | none | **usable now (2026-12-17, series 3)**, daily, the linear perpetual from 2022-03: feed `liquidation_volume`, component `LiquidationShareComponent`; the 2020-2022 history of the 5 inverse contracts not used: measured a poor stand-in (below) |
| derivatives | Long and short accounts; the top 20 % of traders' positioning | Kraken Futures analytics `long-short-info`, `top-traders` | 24: from 2023-05-31; top traders from 2024-01-09 | yes, hourly | yes | none | history short |
| derivatives | **Implied volatility** (DVOL): the options market's expected size of moves → volatility ideas | Deribit (no key) | BTC, ETH from 2021-03-24; SOL 2022-05 to 2022-11 only; none for the others | yes, each minute | yes | none | **usable now (2026-12-17, 08:00)**, as a market-wide reading for every coin: feed `dvol` (BTC's DVOL at each day's end), `local_data/deribit_DVOL_BTC_1d.csv` from 2021-03-24, component `DvolLevelComponent`; two fetches agree on 2,093 days; live: Deribit's public API, not wired (the live bot reads no feed) |
| **trades and the order book** | **Buying against selling volume** (aggressor side): who crosses the spread → flow and liquidity | Kraken Futures analytics `cvd` (buy volume, sell volume) | 24: 2020-02 (5 coins) / 2022-03 / 2023-05, hourly, 0 holes | yes, hourly | yes: closed buckets unchanged; **but** its `cvd` field is a running total from the query's start (not a history): use buy and sell volume | none | **usable now (2026-12-17, series 3)**, daily: feeds `perp_buy_volume`, `perp_sell_volume` (no component yet: the share is `TakerBuyShareComponent`'s measure on another source) |
| trades and the order book | Taker-buy volume of spot bars (the empty `taker_buy_*` columns of our bar files, filled from another venue) | Binance archive spot klines | 24: **2017-08 (BTC, ETH)** / 2020-03 / 2022-05, hourly bars, 0 missing months | not from here (Binance's API: 451); the archive appears the next day | yes | the columns of `local_data/kraken_*.csv` stay empty (Kraken's archive has no aggressor side) | **usable now (2026-12-17, series 2)**, daily: feeds `taker_buy_volume`, `taker_total_volume`, `local_data/binance_<PAIR>_taker_1d.csv`, 47 coins; component `TakerBuyShareComponent`; live: Binance's API from the live host, unknown |
| trades and the order book | **Kraken spot trades one by one, with their side** (buy or sell taker): the venue's own flow | Kraken spot `Trades` (no key) | 24: from each pair's first day (BTC 2013-10, median 2020-05, LDO 2022-05); 2.3 M (LDO) to 122 M (BTC) trades | yes, at once (REST or WebSocket) | yes: trades are final | the recorder captures them live (below) | usable after a build: one long fetch (about 135 hours at one call a second for the 24 coins; 34 h for BTC), then hourly buy/sell volume files |
| trades and the order book | Order book depth (liquidity near the price), spread, slippage of 1k to 1M USD | Kraken Futures analytics `orderbook`, `liquidity`, `slippage` | 24: from 2023-05-31, hourly | yes | yes | none | history short |
| trades and the order book | Order book depth, Binance futures | Binance archive `bookDepth` | 24: from 2023-01-01, 3 to 6 missing days | not from here | yes | none | history short |
| trades and the order book | Kraken spot order book (depth 10) and trades, recorded live | our recorder (`deploy/kraken_recorder/`), 19 pairs | from 2026-07-27 (its launch), on the operator's host, not in git | yes (it is the live feed) | yes | `WhaleFootprintFetcher` (reserved feeds: large trades' imbalance) | history short (5 months); grows by itself |
| **on-chain** | Active addresses, transactions a day; holders' cost (market value against realised value, MVRV) → value, usage | Coin Metrics community API (no key) | 16 coins (not ATOM, AVAX, FIL, GRT, INJ, NEAR, SHIB, SOL): active addresses from 2009 (BTC) / 2017-09 / 2020-12; MVRV 15 coins | yes, daily, 1 to 2 days late (last value 2026-12-15 on 12-17) | **no**: the vendor recomputes history when its method changes (no as-of date) | none | usable after a build, with a 2-day delay and the revision noted |
| on-chain | Exchange inflow and outflow, supply on exchanges | Coin Metrics community | BTC (2011), ETH (2015) only | yes, daily | **no**: the exchange address labels grow over time and the history is recomputed | none | not usable point in time |
| on-chain | BTC transactions, hash rate | blockchain.com charts (no key) | BTC from 2009, daily, 3 holes | yes, daily | mostly yes | none | usable after a build, BTC only |
| on-chain | Value locked in the coin's chain's applications (TVL) | DefiLlama (no key) | 9 platform coins: ETH 2018-02 / 2021-08 / ATOM 2023-04 (DOT not found) | yes, daily | **no**: adapters are fixed and history rewritten | none | not usable point in time |
| on-chain | Stablecoins in circulation (dollars ready to buy crypto) → flow, market regime | DefiLlama stablecoins | one market series from 2017-11-29, daily, 0 holes | yes, daily | mostly yes (supply is on-chain; issuers' list can be revised) | none | usable after a build |
| **sentiment and news** | **Fear and Greed index** (0 to 100) → crowd sentiment, contrarian reversal | alternative.me (no key) | one market series from 2018-02-01, daily, 4 holes | yes, daily: a day's value is stamped and published at 00:00 UTC of that day (the 00:09 UTC probe already had it); the engine uses it one day late (`FEED_DELAY_SECONDS`) | unknown: the method changed over the years, no as-of record | `FearGreedFetcher`, feed `fear_greed`, two components | **usable now (2026-12-17)**: `local_data/fear_greed_daily.csv` from 2018-02-01, `tools/fetch_fear_greed.py`; the bar of day D reads day D-1 (checked on real rows); live: not yet (the live bot reads no feed) |
| sentiment and news | Wikipedia page views of the coin's article (attention) | Wikimedia (no key) | 21 coins (articles for ADA, LDO, NEAR not found by name): BTC, ETH, LTC, DOGE, XLM from 2015-07; median 2020-11; several with long holes | yes, a day is published the next day | yes | none | usable after a build, on the large coins |
| sentiment and news | Social media, news | Reddit (403 here), GDELT (its query API covers recent months only), CryptoPanic, Santiment (key) | | | | none | not reachable without a key or from here |
| **macro and other markets** | **Other coins' bars** (BTC's trend for an altcoin, the market's breadth) → relative value, regime | our Kraken bar files | 48 coins in `local_data/`, from each pair's start | yes (the same candles) | yes | the files; no strategy reads another coin's bars yet | **session 3's layer** (`night20261217-market-layer`) |
| macro and other markets | S&P 500, Nasdaq, VIX, US 10-year yield, broad dollar, Fed funds | FRED csv (no key; it drops a client announcing itself "research-client") | S&P 500 from 2016-12 (FRED keeps 10 years), the others decades; business days | yes: the next US business day | yes for market closes (ALFRED keeps vintages for revised series) | none | **S&P 500 and VIX usable now (2026-12-17)**: feeds `sp500`, `vix` (each close stamped when FRED publishes it), components `EquityMarketMoveComponent`, `VixLevelComponent`; the dollar and the rates after the same small build |
| macro and other markets | The coin's price on another venue (Coinbase premium: US buyers' demand) | Coinbase Exchange (no key) | 23 (TRX not listed): BTC 2015-07, median 2020-12 | yes, at once | yes | none | usable after a build |
| macro and other markets | Gold | our `kraken_PAXGUSD_*.csv` (tokenised gold) from 2019-10 | | yes | yes | the file | with session 3's layer |
| **calendar's events** | Funding settlement hours, options expiry (last Friday), US holidays, halvings | the calendar itself (known in advance) | any | yes | yes: fixed in advance | `HoursToSettlementComponent` | usable now (calendar) |
| calendar's events | FOMC and CPI release dates; token unlocks; exchange listings | Federal Reserve and BLS calendars (published ahead); token unlock sites (key or paid); listing dates from each pair's first trade | | yes for macro dates | yes if the schedule is taken as published then | none | usable after a build (macro dates); unlocks not reachable without a key |
| **volume in more detail** | Trade count per bar (Kraken's own count), hence the average trade size | our bar files (`number_of_trades`) | as price, every coin and bar size but APT (no count) | yes: Kraken spot's public OHLC gives the count per bar (its 8th field), the backtest bars' market | yes | the column, but the bars handed to a component did not carry it (the engine's candles are OHLCV only) | **usable now (2026-12-17)**: feed `trade_count` on the run's bar, component `AverageTradeSizeComponent`; live: not yet (the live bot reads no feed) |

## What became usable on 2026-12-17 (branch `night20261217-data-map`, for the operator's approval)
| Series | Feed (column a strategy reads) | Coins, history | Bars | Component | Live |
|---|---|---|---|---|---|
| Funding rate (derivatives) | `funding_rate`, a rate per hour | 48; Kraken's own from 2025-12-10, Binance's before (BTC 2020-01, most coins 2020) | any | `FundingRateComponent` (`period`: mean over a window) | not yet: the live bot reads no feed (`live/portfolio.py`); the venue's ticker gives it hourly, at once |
| Buying against selling volume (trades and the order book) | `taker_buy_volume`, `taker_total_volume` | 47; Binance spot, BTC, ETH 2017-08, most 2019-2020 | daily only | `TakerBuyShareComponent` | **fetched, not yet usable** (not counted as provided, `data_available.md`): Binance's API from the live host unknown, and **Binance spot's flow, not the venue's**: against the Kraken perpetual's own buy share (2022 on, 41 coins) median daily correlation 0.10, same lean 57 % (BTC 0.27) (`taker_overlap.py`) |
| Fear and Greed (sentiment and news) | `fear_greed`, the prior day's value | one market series, 2018-02-01 | any | `FearGreedComponent` | not yet: the live bot reads no feed |
| Liquidations, open interest, takers' volume on the venue's perpetual (derivatives; trades) | `liquidation_volume`, `open_interest`, `perp_buy_volume`, `perp_sell_volume` | 48; from 2022-03-23 (first coins) to 2023-05; open interest from 2023-03-07 | daily only | `LiquidationShareComponent`, `OpenInterestChangeComponent`, `PerpBuyShareComponent` (the venue's own buying against selling, 03:50) | not yet; the same API gives closed hourly buckets at once |
| US equities and their fear (macro and other markets) | `sp500`, `vix`, each close stamped when FRED publishes it (23:00 UTC of the next trading day) | one market series each; S&P 500 from 2016-12-19 (FRED keeps 10 years), VIX from 2016 as fetched | any | `EquityMarketMoveComponent`, `VixLevelComponent` | not yet: the live bot reads no feed; FRED, one day late |
| Crypto's own implied volatility (derivatives, market-wide) | `dvol`, bitcoin's DVOL at each day's end | one market series, 2021-03-24 on (Deribit) | any (daily values) | `DvolLevelComponent` | not yet: the live bot reads no feed; Deribit's public API, at once |
| The trade count and the average trade size (volume) | `trade_count` (a feed on the run's bar) | every coin but APT, from each pair's start (BTC 2013) | any | `AverageTradeSizeComponent` | not yet; Kraken spot's OHLC gives the count |
A backtest reads these files only, inside their coverage (`trading-bot/local_data/README.md`, 3.3b to 3.3e); a window
before a series' first day is not run ("the dates were not fetched"). Provided (`data_available.md`): price, volume,
trades and the order book, derivatives, sentiment and news, macro and other markets, calendar.

### The funding stand-in against Kraken's own (measured 2026-12-17)
Binance's 8-hour rate against the sum of Kraken's hourly rates over the same 8 hours, 2025-12-11 to 2026-11-30
(`runs/night_20261217/data_map/funding_overlap.py`); poor when the correlation is below 0.3 or the signs agree on less
than 60 % (the rule set before computing):
| Coin | 8-hour periods | Kraken mean (bp / 8 h) | Binance mean | Signs agree | Correlation | Daily correlation | Stand-in |
|---|---|---|---|---|---|---|---|
| AAVE | 1062 | -0.217 | 0.258 | 56 % | 0.38 | 0.426 | **poor** |
| ADA | 1062 | -0.225 | 0.13 | 66 % | 0.51 | 0.591 | good |
| ALGO | 1062 | -0.918 | 0.004 | 54 % | 0.233 | 0.27 | **poor** |
| ATOM | 1062 | -1.796 | -0.783 | 67 % | 0.446 | 0.517 | good |
| AVAX | 1062 | -0.27 | 0.072 | 68 % | 0.578 | 0.661 | good |
| BCH | 1062 | -0.136 | -0.279 | 60 % | 0.4 | 0.47 | good |
| BTC | 1061 | 0.336 | 0.324 | 76 % | 0.529 | 0.616 | good |
| CRV | 1062 | -0.135 | 0.434 | 51 % | 0.244 | 0.281 | **poor** |
| DOGE | 1062 | 0.172 | 0.286 | 70 % | 0.486 | 0.566 | good |
| DOT | 1062 | -0.687 | -0.373 | 68 % | 0.745 | 0.825 | good |
| ETH | 1061 | 0.333 | 0.209 | 75 % | 0.476 | 0.59 | good |
| FIL | 1062 | -0.741 | -0.027 | 58 % | 0.426 | 0.507 | **poor** |
| GRT | 1062 | -2.336 | 0.068 | 50 % | 0.159 | 0.231 | **poor** |
| INJ | 1062 | -0.279 | -0.911 | 58 % | 0.721 | 0.774 | **poor** |
| LDO | 1062 | -0.243 | 0.356 | 50 % | 0.074 | 0.155 | **poor** |
| LTC | 1062 | -0.096 | 0.292 | 57 % | 0.3 | 0.357 | **poor** |
| NEAR | 1062 | -0.196 | 0.382 | 52 % | 0.206 | 0.281 | **poor** |
| ONDO | 2127 | -0.521 | 0.075 | 55 % | 0.188 | 0.374 | **poor** |
| PEPE | 1062 | -0.399 | -0.142 | 66 % | 0.581 | 0.706 | good |
| SUI | 1062 | 0.05 | 0.278 | 64 % | 0.426 | 0.516 | good |
| TAO | 2127 | -0.299 | -0.055 | 61 % | 0.512 | 0.728 | good |
| TRX | 1062 | -0.937 | -0.885 | 76 % | 0.836 | 0.89 | good |
| XMR | 1062 | 1.705 | 1.609 | 76 % | 0.544 | 0.707 | good |
| XRP | 1062 | 0.071 | 0.044 | 69 % | 0.585 | 0.671 | good |
| ZEC | 1062 | -0.179 | -0.113 | 65 % | 0.51 | 0.606 | good |

### The venue's older inverse contracts against the current ones (measured 2026-12-17, 03:30)
Kraken Futures' inverse perpetuals (`PI_<COIN>USD`) hold the venue's flow, liquidations and open interest from
2020-02-26 on BTC, ETH, LTC, XRP and BCH: the only venue history in the choose years. Against the current linear
perpetuals (`PF_`, the live bot's market) on the days both exist (2022-03 on), the funding stand-in's rule (poor below a
0.3 correlation or 60 % same sign; `runs/night_20261217/data_map/inverse_overlap.py`):
| Coin | Days | Buy share: correlation | Same sign | Liquidation share | Open interest change | Buy share in 2022 (the inverse's size then) | Stand-in |
|---|---|---|---|---|---|---|---|
| BTC | 1683 | 0.113 | 59 % | 0.166 | 0.097 | 0.06 (40.2 M USD a day) | **poor** |
| ETH | 1664 | 0.106 | 59 % | 0.12 | -0.005 | 0.063 (23.7 M USD a day) | **poor** |
| LTC | 1478 | 0.102 | 58 % | 0.022 | 0.012 | 0.001 (0.9 M USD a day) | **poor** |
| XRP | 1593 | 0.071 | 56 % | 0.07 | 0.051 | 0.134 (1.7 M USD a day) | **poor** |
Poor on every coin and measure, and already in 2022 when the inverse contract was still large (BTC: 2021 256 M USD a
day, 2022 40 M, 2025 2 M): not a thin-market effect. **Not spliced.** A finding for the research: a day's aggressor
share belongs to its contract (two contracts of the same venue agree at about 0.1; Binance spot and the venue at
0.10): a flow finding on one market does not carry to another.

## The list, series by series (2026-12-18; replaces the ranking of 2026-12-17)
(Session C of the night of 2026-12-18, the operator's plan point c: "list and prioritize each new data individually".
Each row is one series of the map; its history, quality and live source are then taken one by one in this order
(point d): results in "Each series taken one by one" below.)

**The order: one rule, written before ranking** (from the need: a higher yearly return at the accepted worst fall, on
years not used to choose). Compared in this order, the first difference decides:
1. **point in time** (yes or unknown before no: a revised history leaks);
2. **live from a host the bot reaches** (before blocked: a find on a blocked series cannot trade);
3. **per coin on at least 20 of the 24 live coins** before market-wide (a market-wide value is the same on every coin:
   a strategy on it makes one bet repeated 24 times; it stays usable as a filter inside a per-coin strategy);
4. **full choose years**: whole calendar years of 2016-2021 in which the series has values on the median of the 24
   live coins (a find can be chosen on some years and judged on others; `data_use.md`); for a series of events, the
   years with an event on that coin (corrected 01:30: a listing announcement is one event a coin, not four years);
5. **effort**, smaller first: built (a backtest strategy reads it today), S (one fetcher like the night's), M (a few
   hours), L (a day or more). A tie keeps the brief's order.

| # | Series | Kinds of idea it opens | Full choose years (median live coin) | Coins | Live: source, step | Point in time | Effort | State |
|---|---|---|---|---|---|---|---|---|
| **1** | **Funding rate** (Kraken's own; Binance's stand-in before 2025-12-10) | derivatives: carry, crowding reversal or trend | 1 (median coin from 2020-07; Kraken's perpetuals exist only from 2022-03-22, session D: before, a stand-in is the only history) | 24 | Kraken Futures, hourly, at once | yes (0 of 166,000 hours revised, d) | built | **d done**: 10 coins' stand-in poor; cryptohftdata.com (#33) would add Kraken's own from 2025-06-28 |
| **2** | **Trade count per bar** (so the average trade size) | volume in more detail: informed or crowd flow | 1 (each spot pair's start; median coin 2020-03 to 2020-08) | 24 | Kraken spot OHLC, per bar (one more call a coin a cycle: the live candles are the futures') | yes | built | **d done**: Kraken spot's crowd, not the perpetual's (the trade size agrees at 0.00 to 0.26) |
| **3** | Wikipedia page views of the coin's article | sentiment: attention, the crowd arriving | 1 to 3 (with the redirects summed: median first day 2018 to 2020) | 20 | Wikimedia, the next day | yes | S | **d done**: whole and unbroken on 8 coins |
| 4 | Coinbase price against Kraken's (US buyers' premium) | other markets: relative value, demand | 1 (median 2020-12) | 23 (not TRX) | Coinbase Exchange, at once | yes | M | **d done**: usable on 14 of 18 checked; median gap 0.075 %, below a round trip's cost |
| 5 | Kraken spot trades with their side (spot's buying against selling) | trades: flow and liquidity (4 ideas of 1,474) | 1 (median pair 2020-05) | 24 | Kraken spot `Trades`, at once | yes (final) | L (about 135 hours of paging) | **d done on a sample**: does not stand for the perpetual's flow (poor on 3 of 4) |
| 6 | The perpetual's day: takers' buying and selling, liquidations, open interest (Kraken Futures) | derivatives, trades: forced flow, crowding | 0 (Kraken's perpetual market opened 2022-03-22 with 13 coins, the others 2022-06 to 2023-05: session D, matching the analytics files' first days; 5 coins from 2020 on an old contract, measured poor) | 24 | Kraken Futures analytics, hourly buckets | yes | built (daily bars; hourly needs D6) | check years only |
| 7 | The recorder's Kraken spot book and trades | order book, trades | 0 (2026-07) | 19 | it is the live feed | yes | built (reserved) | grows on the operator's host |
| 8 | Basis on Kraken Futures | derivatives: carry | 0 (2022-03) | 24 | analytics, at once | yes | S | rounded to 0.01 %; funding carries most of it |
| 9 | Long and short accounts, top traders, book depth, spread, slippage (Kraken Futures) | derivatives, order book: crowding, liquidity | 0 (2023-05) | 24 | analytics, at once | yes | S | grows |
| 10 | Funding on Hyperliquid | derivatives | 0 (2023-05) | 23 | Hyperliquid, hourly | yes | S | grows |
| 11 | The dollar, US rates, the Nasdaq | macro: regime | 6 | market-wide | FRED, next trading day | yes for the yields; the dollar and the Nasdaq revised by rounding-size amounts (d) | S (the S&P's fetcher) | **d done** |
| 12 | FOMC and CPI dates | calendar's events | 6 | market-wide | published ahead | yes (2 unscheduled meetings in 2016-2021) | S | **d done** (FOMC; CPI: BLS refuses this host) |
| 13 | BTC transactions, hash rate | on-chain | 6 | market-wide (BTC) | blockchain.com: **10 days late** tonight (d) | mostly | S | **d done**: not usable live from this source |
| 14 | **S&P 500 and VIX** | macro: risk appetite, regime | 5 (FRED keeps the S&P 10 years) | market-wide | FRED, next trading day | yes | built | usable |
| 15 | Stablecoins in circulation | on-chain: flow, regime | 4 (2017-11) | market-wide | DefiLlama, daily | not measurable yet (a first vintage saved, d) | S | **d done** |
| 16 | **Fear and Greed** | sentiment: contrarian reversal | 3 (2018-02) | market-wide | alternative.me, daily (used a day late) | unknown (no as-of record) | built | usable |
| 17 | Gold (PAXG on Kraken) | other markets | 2 (2019-10) | market-wide | Kraken candles | yes | S (with session B's layer) | waits for B |
| 18 | **Implied volatility (bitcoin's DVOL)** | derivatives: volatility | 0 (2021-03) | market-wide | Deribit, at once | yes | built | usable |
| 19 | Other coins' bars | other markets: relative value, regime | as price | the run's list | the same candles | yes | session B tonight | B |
| 20 | Calendar: funding settlement hours, options expiry, halvings | calendar | any | any | fixed in advance | yes | built | usable |
| | **Blocked** (live not reachable from here; the live host unknown) | | | | | | | |
| 21 | Binance spot taker-buy volume (another market's flow) | trades: flow | 1 (median 2020-03) | 24 | Binance API: 451 here | yes | built (daily) | fetched, not usable: 0.10 correlation with the venue's flow |
| 22 | Binance futures basis | derivatives | 1 | 24 | Binance API: 451 | yes | S | blocked |
| 23 | Binance open interest, long/short, taker ratio | derivatives | 0 (median 2021-12) | 24 | Binance API: 451 | yes | S | blocked |
| 24 | Binance futures book depth | order book | 0 (2023-01) | 24 | Binance API: 451 | yes | S | blocked |
| 25 | Social media and news | sentiment | | | Reddit 403, GDELT recent only, others keyed | | | not reachable |
| 26 | Token unlocks; exchange listings | calendar's events | | | unlocks keyed or paid; listings from each pair's first trade | yes | S (listings) | unlocks not reachable |
| | **Not point in time** (leak unless the revision is measured) | | | | | | | |
| 27 | On-chain activity and MVRV (Coin Metrics) | on-chain: value, usage | 4 (median 2017-09) | 16 | daily, 1 to 2 days late | **no** (recomputed) | S | not usable as is |
| 28 | Exchange inflows and outflows (Coin Metrics) | on-chain: flow | 6 | BTC, ETH | daily | **no** | S | not usable |
| 29 | Value locked (TVL) | on-chain | 0 to 3 | 9 | daily | **no** | S | not usable |
| | **The history of a series above, not a series of its own** | | | | | | | |
| 30 | Binance USD-M funding | (#1 before 2025-12-10) | | 24 | live uses Kraken's own | yes | built | the stand-in |
| 31 | The operator's bulk Kraken funding export | (#1, Kraken's own from 2022-03-22) | 0 | 19 checked | | yes | the operator copies it | would replace 2,940 to 4,074 stand-in rows a coin (each coin's Kraken listing, 2022-03 to 2023-04, to 2025-12-10); 2020-2021 stays Binance's |
| 32 | Kraken's old inverse contracts (2020-2022) | (#6 before 2022) | 2 on 5 coins | 5 | closed | yes | fetched | measured poor: not spliced |
| 33 | cryptohftdata.com (session D, branch `night20261218-data-sources`, 100bc305037) | (#1, #5, #6, the order book: Kraken Futures' own funding, open interest, liquidations, trades with their side, book) | 0 (from 2025-06-28) | 24 | (a history source; live stays Kraken's API) | yes | S | free; exact against Kraken on one hour of BTC (D's check); gives about 6 months of the venue's own funding before Kraken's rolling year |
**Added from session D's search (2026-12-18, `NIGHT_20261218_DATA_SOURCES_RUN.md` stage 4), placed by the same rule**
| # | Series | Kinds of idea | Full choose years | Coins | Live | Point in time | Effort | Place by the rule |
|---|---|---|---|---|---|---|---|---|
| 34 | Kraken Futures market history: every execution (maker, taker, type) and every order event of the perpetual | trades, order book: the venue's own flow and book | 0 (2022-03-23; BTC's old inverse 2021-05-27) | 24 | the same API, at once | yes | S (paged, 1,000 a call) | with #6 (the venue's own, check years only); **d: as session D sampled it** (every execution, 2022-03-23; not checked further: check years only) |
| 35 | Binance listing and delisting announcements, with their publication time | calendar's events: attention, flows into a coin | 0 to 1 (the archive from 2017-10, but a coin has one listing and few other events: years with an event) | the coins Binance names | its website, at once | yes (publish time kept) | S | after #5 (per coin, events); **d: listed** (few events a coin: not checked further) |
| 36 | Upbit's won prices (the Korean premium) | other markets: demand of another country's buyers | 4 on BTC, ETH, XRP, BCH (2017-09); the others later | 17 of 19 checked | Upbit API, at once | yes | M | **d done**: one market-wide premium (the same on every coin): with the market-wide series |
| 37 | Bitfinex margin longs and shorts (another market's positioning: against Kraken's long/short accounts -0.08 to 0.09, poor on 12 of 12, session D) | derivatives: another crowd's positioning | 5 on BTC, ETH, LTC (2016-11); most coins 2019-2021 | 17 | Bitfinex, at once | yes | S | with the market-wide (fewer than 20 coins): an idea of its own, never a reading of our venue |
| 38 | Bitfinex's dollar lending rate (the price of leverage) | derivatives: leverage demand | 5 (2016-07) | market-wide | Bitfinex, at once | yes | S | after #11; **d done** |
| 39 | CFTC positions on CME bitcoin futures, by trader group | macro, derivatives: institutions' positioning | 3 (2018-04) | market-wide | CFTC, weekly (Friday) | yes at publication | S | after #14; **d done** |
| 40 | GDELT news volume and tone | sentiment and news | 6 (2015-02) | market-wide | at once (15 min) | yes | L (a heavy scan) | after #13 |
| 41 | Raw blocks (Blockchair dumps): on-chain point in time for BTC, ETH, LTC, BCH, DOGE | on-chain | 6 | 5 | daily | **yes** (raw chain) | L | with #13 |
| 42 | Scheduled events on the venue: Kraken's status page (`status.kraken.com/history.json`), each event with the minute Kraken announced it and the time it planned (upgrades, forks, migrations, maintenance) | calendar's events: a known event ahead (a fork, a network upgrade): positioning before it, the move after | events from 2016 (3,855; 54 upgrades, forks, migrations, 15 on our coins: ETH, BCH, ATOM, FIL): few per coin, so 0 to 1 by the rule's years-with-an-event | the coins named | the same page, at once | **yes if read at the announcement minute**: an event is usable from the minute Kraken announced it, never from its planned time (a backtest that dated it at its planned time, or knew it before its announcement, would leak) | S | candidate (session D, commit `1a9ddec8218`, 2026-12-18); with it: Binance announcements (#35), KuCoin's (2019), Ethereum's fork list; token unlocks left out (no free clean source) |
| - | Gate funding (a stand-in worse than Binance's: poor on 12 of 19), Deribit funding (BTC, ETH from 2019-04: a good stand-in there), Bybit's perpetual trades with side (another market's flow: does not carry, 0.175 for Binance's) | (#1 and #5's history) | | | | | | not series of their own |

Every row of the map is in this list: the venue perpetual's open interest, liquidations and takers' volume (three map
rows, one source and one build) are #6; Kraken Futures' long/short accounts and its book depth (two rows) are #9; the
FRED row is split into #11 and #14, the calendar's events row into #12 and #26; #32 is the map's section on the old
inverse contracts.

## Each series taken one by one (2026-12-18, session C; the operator's plan point d)
For each series, in the list's order: its history (source, first and last date per live coin, holes), its quality (a
check fixed before reading: against a second source where one exists, the stand-in measure where history is another
market's), its live source (really called: delay, frequency). Scripts and outputs: `runs/night_20261218/data_mechanism/`;
the record: `runs/NIGHT_20261218_DATA_MECHANISM_RUN.md`. The five final coins: dates and counts only.

| # | Series | History | Quality (the check, then the result) | Live source (called) | Verdict |
|---|---|---|---|---|---|
| 1 | Funding rate | `krakenfutures_<COIN>_funding_1h.csv`, 24 of 24: Kraken's own hourly from 2025-12-10 (10 missing hours, the same on every coin); Binance's stand-in from 2020-01 (BTC, BCH, ETH) to 2022-09 (LDO), median 2020-07; Kraken's perpetuals exist only from 2022-03-22 | not revised: the file against a new call, **0 of 166,229 hours changed** (19 coins); the stand-in: good on 15, poor on 10 of 25 (2026-12-17); the operator's bulk export would replace 2,940 to 4,074 stand-in rows a coin (listing to 2025-12-10), never 2020-2021; cryptohftdata.com adds Kraken's own from 2025-06-28 | `historicalfundingrates` (a rolling year: from 2025-12-17 09:00 today) and `tickers`; the row stamped 00:00 published **at 00:00:00**, the ticker by 00:00:12; hourly | usable; the choose years are Binance's |
| 2 | Trade count | `number_of_trades` of the price files, 24 of 24, 0 bars without a count (1d, 1h); from 2013-10 (BTC) to 2022-06 (NEAR), median 2020-03 to 08 | (a) the archive against Kraken spot's live API, same pair and day: **within 1 % on 370 of 370 days, 19 coins** (8 exact; 11 archive +0.1 % to 2025-09); (b) the market the bot trades: Kraken Futures' own count (analytics `trade-count`, from each perpetual's opening): the day's activity moves together (log change correlation 0.46 to 0.87, poor on **0 of 19**), but **the average trade size does not (0.00 to 0.26, same sign 51 to 59 %: poor on 19 of 19)** | Kraken spot OHLC: the 23:00 hour's count **final at 00:00:07**, unchanged after; hourly; the futures' count: analytics, hourly buckets | usable as **Kraken spot's crowd** (a find on it trades the perpetual on spot's activity: live needs one Kraken spot call a coin a cycle); a reading of the perpetual's own crowd needs the futures' count (from 2022-03: check years only) |
| 3 | Wikipedia views | Wikimedia's daily views by people (agent `user`), from 2015-07, of each coin's English article **and every title redirecting to it, summed** (an article renamed keeps its old views under the old title: Polkadot's current title has views from 2024-09 only, the sum from 2017-12; Cardano's 2021-04 against 2018-01; Tron's 2024-03 against 2018-01; XRP's 2018-08 against 2015-07): 20 of 24 live coins (no article found under the names tried for ATOM, CRV, LDO, NEAR); first summed day 2015-07 (BTC, ETH, LTC, DOGE, XRP, XLM) to 2023 (GRT, INJ); days without a view after the first: 0 on 9 of 15 portfolio coins with an article, AAVE 2,326, DOT 1,073, TRX 541, AVAX 257, ADA 211 | the checks fixed before reading: (Q1) breaks (a 30-day median below a tenth of the 90 days before): 0 on 12 of 15, AAVE 2 (2025), ADA 1 (2018-05), TRX 2 (2019); (Q3) machines: from 2020-05 Wikimedia splits automated traffic out; its median share of user + automated is 8 % (ETH) to 22 % (XRP), INJ 50 %: before 2020-05 the `user` count holds an unknown part of it; no second source of page views exists | Wikimedia's API: 2026-12-17's views were not there at 01:32 UTC on 12-18 and were there at 03:47 (`live_probe/wiki_publication_probe.txt`; between them Wikimedia refused this host, 429): a day is known about 2 to 4 hours after its end; the feed's stamp (the end of the next day) keeps a day of margin | usable on the 8 coins with whole, unbroken history (BTC, ETH, LTC, DOGE, XRP, BCH, FIL, ALGO): **readable by a strategy on the merged branch** (`night20261218-data-on-market-raw`: its feed and, for the lending rate and the yields, a component): `tools/fetch_wikipedia_views.py`, `local_data/wikipedia_<SYMBOL>_views_1d.csv` (8 files, coverage, tests), each day stamped at the end of the next. **For v8** (it loses mostly on coins moving on their own): a surge of attention on one coin is the crowd arriving on it, often near its own top: a per-coin filter or signal for the falls that are one coin's own |
| 4 | Coinbase against Kraken | Coinbase's daily candles, 23 of 24 (no TRX): BTC 2015-07, ETH 2016-05, LTC 2016-08 ... NEAR, INJ, LDO 2022; median 2020-12; 0 missing days | against Kraken's own closes (both at 00:00 UTC), the rule fixed before (median gap below 0.5 % and fewer than 1 % of days beyond 2 %): **usable on 14 of 18** (BTC, ETH, LTC fail on 2015-2017's large gaps, INJ on 1.3 % of days); median gap **0.075 %** (0.02 to 0.13 % by coin, smaller each year); two fetches of a past month equal (31 of 31 days) | Coinbase Exchange hourly candles (`live_probe/coinbase_probe.py`, 00:59 to 01:06 UTC): the 01:00 candle first seen at **01:04:53**, and the 00:00 candle's close and volume final only then (the endpoint is refreshed about every 5 minutes); so a bar deciding a few seconds after the hour would read Coinbase's close about 5 minutes late: the feed must declare a delay (5 minutes, i.e. the next hourly bar) or read the trades endpoint | usable with a delay; the gap is mostly below a round trip's cost: only its large moves can matter |
| 5 | Kraken spot trades with their side | from each pair's first day (the map; BTC 2013-10, median 2020-05); the full fetch is about 135 hours of paging | **sampled before building**: does spot's buying against selling stand for the perpetual's? 120 random hours each, 2023-01 to 2026-11, spot's taker buy share against the perpetual's (analytics `cvd` buckets), the stand-in rule: BTC 0.352 (60 % same sign: just good), **ETH 0.201, XRP 0.105, ADA -0.003: poor on 3 of 4** | Kraken spot `Trades`, at once (1,224 trades an hour on BTC, 176 on ADA: 1 to 3 calls an hour a coin) | **not worth the 135-hour fetch for our market**: spot's flow is spot's crowd (as the trade size and Binance's flow); the perpetual's own flow is #6 and #34, from 2022-03 |
| 36 | Upbit's won price against Kraken's (the Korean premium) | Upbit daily candles (a day from 00:00 UTC), 17 of 19 portfolio coins (not LDO, LTC): BTC, ETH, XRP, BCH 2017-09-25, ADA 2017-10, TRX 2018-04, ATOM 2019-05, DOT 2020-10, most 2021-2022, CRV 2026-08; 0 to 3 missing days; 0 days without a trade; the won rate: FRED DEXKOUS (`upbit_premium.py`, `.json`) | the premium's median by year **is nearly the same on every coin** (2017: 2.5 to 3.2 %, 2020: -0.4 to -0.6 %, 2021: 3.2 to 3.4 %, 2024: 2.2 %, 2026: 0.3 %): it is the won market's premium (capital controls), one market-wide value, not a per-coin one; 35 to 37 days beyond 20 % on BTC, ETH, XRP, BCH, all in the 2017-2018 boom (the premium was real then) | Upbit's API, at once (today's candle forming at 00:00 UTC) | usable as a **market-wide** series (4 choose years on BTC, ETH, XRP, BCH): moves to the market-wide group of the list |
| 6 | The perpetual's day (takers' buying and selling, liquidations, open interest) | `krakenfutures_<COIN>_analytics_1d.csv`, 24 of 24: from each perpetual's opening (2022-03-23 on 10 of 19 portfolio coins, the others 2022-06 to 2023-04; open interest from 2023-03-07), 0 missing days | revision, the stored file (2026-12-17) against a new call (01:17 UTC): **4 of 120,493 values differ**, all the liquidations of 2026-03-27 (BTC, LDO, NEAR, XRP); the API gives that day a different value depending on the query's start (BTC: 3.86 from an earlier start, 7.72 from that day, = the sum of its 24 hourly buckets; stored 7.70): one inconsistent day, not a revision of history; a day built from the hourly buckets avoids it | Kraken Futures analytics: the current day's bucket is served while it forms (the fetcher keeps closed days only); the closed day at once after 00:00 UTC | usable (daily bars; D6 for shorter); check years only |
| 7 to 10 | The recorder's book and trades; Kraken Futures' basis, long/short accounts, top traders, book depth; Hyperliquid funding | from the map's checks (`runs/night_20261217/data_map/checks.csv`): basis 2021-07 (old inverse) / median 2022-03-22, 0 holes; long/short and book depth 2023-05-31, top traders 2024-01-09, 0 holes, 24 of 24; Hyperliquid 2023-05; the recorder 2026-07 on the operator's host | not checked further tonight: no choose year on any coin (a find could only be judged, never chosen), so their quality is measured when a run needs them (the basis is rounded to 0.01 %: the map) | the venue's analytics at once (the map); the recorder is itself live | listed; check years only |
| 11 | The dollar, US rates, the Nasdaq (FRED) | the broad dollar from 2006, the 10-year and 2-year yields from 1962 and 1976, Fed funds from 1954, the Nasdaq from 1971, all to 2026-12-16 (the dollar to 12-11: weekly publication) | revision, the check fixed before: today's values against the values as published on 2022-01-03 (ALFRED), every day of 2016-2021 (`fred_more.py`, `fred_more.json`): **the yields and Fed funds 0 changed; the dollar 1,472 of 1,492 days revised** (median 0.002 %, at most 0.05 %: far below a day's move), **the Nasdaq 617 of 1,512** (median 0.00004 %, one day 0.38 %), the VIX 1 of 1,511 (0.54 %); the S&P 500's vintages are not served (404: its licence), so its revision cannot be measured | FRED, a day late (the dollar a week late) | the 10-year and 2-year yields: **readable by a strategy on the merged branch** (`night20261218-data-on-market-raw`: its feed and, for the lending rate and the yields, a component) (`fred_DGS10_1d.csv`, `fred_DGS2_1d.csv` from 2016-01, `MacroFetcher.DATA_SERIES`, tests); the dollar and the Nasdaq left out (revised; exact only from ALFRED's vintages), Fed funds left out (a value every calendar day, published the next business day). **For v8:** a rising 2-year yield marks tightening, when risk assets fall together: a market-wide filter for v8's falls where every coin drops at once (less for a coin falling on its own) |
| 12 | FOMC meeting dates | the Fed's calendar pages: every meeting from 2016 (8 scheduled a year, 2016 to 2026); 2027's schedule already published | the schedule is published a year ahead, so a scheduled meeting is known in advance; the exceptions are unscheduled meetings, known only when held: 2 of 50 in 2016-2021 (2020-03-02, 2020-03-15); CPI dates: BLS refuses this host (session D) | the Fed's page, a year ahead | usable (scheduled meetings); CPI dates not reached |
| 13 | Bitcoin's transactions and hash rate (blockchain.com) | daily from 2009-01, 1 gap | not measured (no vintages) | **at 01:30 UTC on 2026-12-18 the newest value is 2026-12-08's: 10 days late** | not usable live from this source; the raw chain (#41, Blockchair) instead |
| 14 | S&P 500, VIX | FRED, S&P 500 from 2016-12-19 (FRED keeps 10 years), VIX from 2016-01 | revision: **0 of 2,511 and 0 of 2,789** values changed against a new call | FRED: at 01:17 UTC on 2026-12-18 the newest close is 2026-12-16's; 12-17's comes during 12-18 (the stamp rule: 23:00 UTC of the publishing day) | usable, a day or more late |
| 15 | Stablecoins in circulation (DefiLlama, dollar-pegged total) | 3,307 days, 2017-11-29 to 2026-12-18 00:00, 0 missing days | revision: not measurable (no past publication kept by the source); **a first vintage saved tonight** (`stablecoins_usd_vintage_20261218.csv`), so a later call can measure it | DefiLlama, the day's row at 00:00 UTC | usable after its revision is measured (a month from now) |
| 38 | Bitfinex's dollar lending rate (30-day loans; the price of leverage) | 3,780 daily candles, 2016-07-31 to 2026-12-17; 12 missing days (9 in 2016-08, after Bitfinex's hack) | no second source; how it moves with leverage on our market: its weekly mean against the 19 coins' mean funding, 2020 on: level 0.29, weekly changes 0.30 (`bitfinex_lending.py`); median rate a year: 26 % in 2017, 7 % in 2018 and 2021, 17 % in 2023, 9 % since | Bitfinex's public candles, at once (minute candles) | **readable by a strategy on the merged branch** (`night20261218-data-on-market-raw`: its feed and, for the lending rate and the yields, a component): `tools/fetch_bitfinex_lending.py`, `local_data/bitfinex_fUSD_p30_1d.csv`, 3,779 days, coverage, tests; 31 days at exactly 0 in 2016-2017. **For v8** (it loses when the market falls hard): expensive leverage means crowded longs, the ground of a liquidation cascade: a market-wide filter that cuts v8's longs when the rate is high against its own past aims straight at v8's hard falls |
| 39 | CFTC positions on CME bitcoin futures (legacy report: open interest, speculators' longs and shorts) | 454 weekly reports, 2018-04-10 to 2026-12-14, no week missing (holidays move a report a day) | when a value is known: the positions of a Tuesday are published the Friday after (15:30 New York): a backtest must stamp each report at its publication, about 3.5 days after its date, never at its date; revision not measured | the CFTC's public API, weekly | usable as a market-wide, weekly reading, 3 choose years |
| 16 | Fear and Greed | alternative.me from 2018-02-01 | revision: **0 of 3,237** values changed against a new call (the night before: unknown) | the API at 01:18 UTC: the newest value is 2026-12-17's, and its own `time_until_update` says the next one is 78 minutes overdue: publication is not at 00:00 sharp; the engine's one-day delay covers it | usable |
| 17 | Gold (PAXG, tokenised gold, on Kraken) | `kraken_PAXGUSD_1d.csv` from 2019-10-29 to 2026-11-26, 0 missing days; hourly to 2026-11-17 with 4,233 hours without a trade (a thin market) | against a second source, Coinbase's PAXG closes (from 2025-05-08 only, 568 days): median gap 0.036 %, 0 days beyond 2 % (`paxg_check.json`); against gold itself not measured (no free gold history reached: FRED's gold series is discontinued, Yahoo refuses this host) | Kraken spot candles, at once | usable as a market-wide series once given a feed (the run's other coins read only the run's own list, where PAXG is not); 2 choose years; not built |
| 18 | DVOL (bitcoin's implied volatility) | Deribit, from 2021-03-24 | revision: **0 of 2,093** values changed | Deribit's daily candle: the current day served while it forms (the fetcher keeps closed days); closed at 00:00 UTC | usable |
| 42 | Scheduled events on the venue (Kraken's status page) | `status.kraken.com/history.json` (46 pages, 4,093 incidents) and each incident's detail; on the 24 live coins **132 scheduled events** (from 2018-11-14: the details' first announcement), most of them deposit, withdrawal or funding maintenance; **14 network events** (upgrades, forks, migrations: BTC 5, ETH 2, FIL 2, BCH 2, ATOM 2, INJ 1) (`kraken_events.py`, `.json`) | the checks fixed before reading: announced before the planned start on **132 of 132** (lead time: 10th percentile 2 minutes, median 10.5 hours, 90th 117 hours); **rescheduled after the announcement on 69 of 132** (more than one 'scheduled' update): the planned time read today is often a later revision, so a backtest must read each event at its announcement minute with the planned time as it stood at each update, never today's | the same page, at once | candidate: 14 network events in 8 years on our coins is too few for a per-coin idea; the maintenance windows (132) are about deposits, not trading; not built |

## What the next research runs could test, from this map (2026-12-18)
The need: a higher yearly return at the accepted worst fall on years not used to choose. v8 loses when the market falls
hard, mostly on coins moving on their own. A run needs a series a strategy can read (a feed) with choose years; the
order follows the list's rule and what each series aims at in v8.
| Order | Series (state) | Choose years | What it aims at in v8 | Ready for a run |
|---|---|---|---|---|
| 1 | Funding (feed `funding_rate`) | 1 (stand-in) | crowded longs paying to hold: carry, and the reversal after crowding; per coin | now (the funding run exists; its 10 poor stand-in coins named in `coverage.yaml`) |
| 2 | Bitfinex's lending rate (data ready) | 5 | expensive leverage before liquidation cascades: a filter for the hard falls, market-wide | on the merged branch (launched 03:32) |
| 3 | US yields (data ready) | 6 | tightening, when every coin falls at once: a regime filter | the same |
| 4 | S&P 500, VIX (feeds) | 5 | risk appetite outside crypto: a regime filter | now |
| 5 | Wikipedia views (data ready, 8 coins) | 1 to 6 by coin | the crowd arriving on one coin, near its own top: per coin, for a coin's own falls | on the merged branch |
| 6 | The trade count (feed `trade_count`) | 1 | Kraken spot's crowd (large against small trades); per coin | now (the trade-size run exists) |
| 7 | Fear and Greed (feed) | 3 | the crowd's mood: contrarian at extremes | now |
| 8 | The perpetual's day (feeds, daily) | 0 | forced flow, crowding on our venue | now, judged on the check years only |
A run on a market-wide series makes one bet on every coin: its value for the portfolio is in the falls it avoids, read
on the worst stretches (`period.md`), more than in its own return.

## What the repository already holds (checked)
| Item | What it holds | Read by the workflow? |
|---|---|---|
| `trading-bot/local_data/AVAXUSDT_funding_8h.csv`, `SOLUSDT_funding_8h.csv` | Binance 8 h funding, 2023-11-27 to 2025-10-28, 2,104 rows each; not the venue (Binance), and SOL is a final coin | no: the workflow's venue is Kraken, which reads `krakenfutures_<SYMBOL>_funding_1h.csv` (until 2026-12-17 its protocol dropped the feed altogether) |
| `live_preparation/funding/data/` | Kraken hourly (25 portfolio coins, 2025-11-26 to 2026-12-02) and Binance 8 h (25 coins, listing to 2026-11-30), fetched 2026-12-02 for the funding check | no (a check's data) |
| `trading-bot/data/fetchers/funding_rate_fetcher.py` | ccxt funding history; on the Kraken venue it routes to `krakenfutures` (hourly, cache key `krakenfutures_<SYMBOL>_funding_1h`), which returns 12 months only | registered when a component reads `funding_rate`; on Kraken read from its local file only since 2026-12-17 (`outside_source`), dropped before |
| `trading-bot/data/fetchers/fear_greed_fetcher.py` | alternative.me daily index, used one day late | no file on disk until 2026-12-17 (`local_data/fear_greed_daily.csv` since) |
| `trading-bot/data/fetchers/whale_footprint_fetcher.py` | large trades' imbalance from the recorder's shards; reserved feeds (`RESERVED_FEED_REGISTRY`), released only by a policy entry | no |
| Kraken recorder (`deploy/kraken_recorder/`, `strategy-research/tools/recorder/`) | L2 book depth 10 and every trade, 19 pairs, since 2026-07-27 on the operator's host | no: its files are not in this repository |
| The `taker_buy_*` columns of `local_data/kraken_*.csv` | empty on every row: Kraken's OHLCVT archive gives no aggressor side | no (`data_available.md`) |
| Components reading other data | `FundingRateComponent`, `FundingRateMeanReversionComponent` (funding), `FearGreedComponent`, `FearGreedContrarianComponent` (sentiment) | none ever ran in the workflow before 2026-12-17 (no file, feed dropped); readable since, with the night's new ones (above) |

## Hosts that refused (for the operator; not worked around)
| Host | Answer | What it would give |
|---|---|---|
| `fapi.binance.com`, `api.binance.com` | 451 (restricted location) | Binance live funding, open interest, taker volume (the archive `data.binance.vision` works, a day late) |
| `api.bybit.com` | 403 (country) | Bybit funding, open interest |
| `www.bitmex.com` | 403 | BitMEX funding from 2016 (the longest funding history: BTC, ETH) |
| `www.reddit.com` | 403 | social sentiment |
| `query1.finance.yahoo.com` | 429 | equities, gold, the dollar (FRED gives most of it) |
| `api.glassnode.com`, `open-api.coinglass.com`, `min-api.cryptocompare.com`, Santiment | 401 / key required | on-chain and derivatives aggregates |
| `stooq.com` | a JavaScript page | equities (FRED gives them) |
| `trends.google.com` | 400 (no public API) | search interest |

## What this card does not do
It fetches no data and changes no code itself: the series made usable on 2026-12-17 were built in the night's run
(`runs/NIGHT_20261217_DATA_MAP_RUN.md`), on its branch, for the operator's approval.
