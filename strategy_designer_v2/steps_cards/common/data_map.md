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

## The ranking (2026-12-17): what a series could bring, against its effort
(Made at 00:50, before the builds; what each became is in "What became usable" above. Series 2 was built from Binance's
daily spot bars; its live source is Binance's API from the live host, unknown.)
One rule: a series ranks by **what it lets the research find that it cannot today** (new kinds of idea, question 1
and 2), **whether a find can be chosen on some years and judged on others** (history in the choose part, 2016-2021,
and after), **whether the live bot can trade it** (the venue's own series, live), **how many live coins it covers**,
against **the effort** to make it readable by a strategy in the backtest.
| Rank | Series | Kinds opened | History (choose / check) | Live | Coins | Effort | Why this rank |
|---|---|---|---|---|---|---|---|
| **1** | **Funding rate** (Kraken's own, Binance's before it) | derivatives; carry, crowding reversal or trend | 2020-2021 / 2022-2026 (Binance from 2020-01, median coin 2020-07; Kraken's own 12 months) | yes, the venue, hourly | 24 of 24 | **smallest**: the feed, two components and the cost mechanism exist; the files, the venue rule and a local read are missing | the only non-price series with two choose years, on every coin, live on the venue; the same files count the cost the backtest misses (stage C: 2.25 points a year) |
| **2** | **Buying against selling volume** (aggressor side): Binance spot taker-buy volume for history, Kraken's own trades live | trades and the order book; **flow and liquidity** (4 ideas of 1,474) | 2017-2021 (BTC, ETH from 2017-08; median coin 2020-03) / 2022-2026 | yes, from Kraken's trades (a different venue from the history: their agreement to measure) | 24 of 24 | medium: hourly files from the monthly archives; a live builder from Kraken's trade feed | the longest history of any non-price series per coin, and the flow kind the portfolio lacks; its weakness is the venue change at live |
| **3** | **Liquidations, buy/sell volume, basis, open interest** on Kraken Futures (one source, one fetcher) | derivatives, trades; forced flow, crowding | 2020-02 on 5 coins (BTC, ETH, LTC, XRP, BCH) / 2022-03 on all | yes, the venue, hourly | 24 of 24 (5 with 2020-2021) | small: one paginated API, the format of funding | the venue's own series, live and point in time; but history before 2022 only on 5 coins: a find can rarely be chosen on the choose part |
| 4 | Fear and Greed | sentiment; contrarian reversal | 2018-2021 / 2022-2026 | yes, daily | one market series | smallest (the feed exists) | cheap, but one market-wide number: a strategy on it is one bet repeated on every coin |
| 5 | Macro (S&P 500, VIX, dollar, rates) | macro and other markets; regime | decades | yes, one day late | one market series each | small | the one-day delay and the weak link to hourly crypto moves; with session 3's layer, other coins first |
| 6 | On-chain activity and MVRV (Coin Metrics) | on-chain; value, usage | 2017+ on 16 coins | yes, 2 days late | 16 | small | the history is not point in time (revised): leaks unless the revision is measured |
| 7 | Implied volatility (DVOL) | derivatives; volatility | 2021-03+ | yes | BTC, ETH | small | 2 coins; usable as a market reading for others |
| - | Open interest and book depth from 2023, Hyperliquid, Wikipedia, stablecoins, TVL | | from 2023, or revised, or partial | | | | history short or not point in time; listed for later |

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
