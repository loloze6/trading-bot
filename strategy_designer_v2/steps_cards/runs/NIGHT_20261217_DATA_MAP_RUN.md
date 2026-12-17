# Night of 2026-12-17, session 4: the data map (branch `night20261217-data-map`)

## The need (re-read at each stage)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."**

**This session's own need:** know every kind of data a strategy could read beyond a coin's own price, volume and the
calendar, each one really checked, and make the first ready one usable by the research workflow. Why: 1,474 ideas
tested, none reads derivatives, the order book, on-chain records, sentiment or other markets
(`common/idea_category.md` question 1; `common/data_available.md`: "Provided: price, volume, calendar"); a new kind of
information is the most direct way to strategies unlike the ones held (topic 61).

Plan: `NIGHT_20261217_RUN.md` (session 4). Expected outcomes, written there before the night: the map written with
checks really made; one source ready or none.

Scripts and their outputs: `night_20261217/data_map/`. Times in UTC.

## Stage A: the map (00:07 to 00:50)
**Written:** `common/data_map.md` (the business definition, one table of 33 series over the eight kinds, the
repository's holdings, the hosts that refused). **Checked on the sources themselves**, on the 24 live coins:
`VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/check_sources.py` (jobs run one by one
with `--only <job>` when one was slow, then joined) → `checks.csv`, 527 rows (series x coin: first, last, step, count,
holes, longest hole).

**What the checks found (counts):**
| Finding | Measured |
|---|---|
| Kraken Futures' funding history is a rolling 12 months | 24 of 24 coins from 2025-12-10 today; the same call on 2026-12-02 started 2025-11-26: what is not saved is lost |
| Kraken Futures' analytics hold derivatives and flow on the venue itself, without a key | 7 series (open interest, buy/sell volume, liquidations, basis, long/short accounts, top traders, book depth) on 24 of 24 coins, 0 holes; buy/sell volume and liquidations from 2020-02-26 on 5 coins (BTC, ETH, LTC, XRP, BCH: the old inverse contracts), 2022-03 to 2023-05 on the others |
| Binance's public archive (not its API) answers from here | funding, basis, open interest and taker volume for 24 of 24 coins; funding from 2020-01 (median coin 2020-07); spot taker-buy volume from 2017-08 (BTC, ETH; median 2020-03); 0 missing months |
| Kraken spot's trade history has the aggressor side, from each pair's first day | 24 of 24; 2.3 M to 122 M trades a coin: ~135 hours of paging for all |
| Free on-chain history | Coin Metrics community: 16 of 24 coins (active addresses, transactions, MVRV), not point in time; exchange flows on BTC, ETH only |
| Sentiment | Fear and Greed from 2018-02-01 (4 holes); Wikipedia views on 21 coins |
| Live: the ticker's current funding rate is the published history's row of the hour | 3 of 3 coins checked at 00:16 (BTC -6.99e-6, ETH -1.78e-6, ADA 2.49e-5 = the 00:00 row) |
| Hosts refused | Binance API (451), Bybit (403), BitMEX (403), Reddit (403), Yahoo (429), keyed sources (401) |

## Stage B: the ranking
In `common/data_map.md`, "The ranking". The first three: **(1) the funding rate** (the only non-price series with
two choose years on all 24 coins, live on the venue, and the smallest build: feed, components and cost mechanism
exist), **(2) buying against selling volume** (the longest per-coin history, the flow kind the portfolio lacks; live
from another venue's trades), **(3) Kraken Futures' liquidations, flow, basis and open interest** (the venue's own,
live, but before 2022 on 5 coins only).

## Stage C: what the live portfolio already bears in funding
**Question:** the live bot trades Kraken Futures perpetuals (`live_preparation/02_market_data.md`): it pays or receives
funding every hour. What would the live portfolio (v8 on 24 coins, `trading-bot/portfolios/v8_24coins/portfolio.json`,
at its own sizing) have paid, year by year, and does the backtest count it?

**Does the backtest count funding? No.**
| Where | What it says |
|---|---|
| `trading-bot/config/cost_model.yaml`, `perp.funding` | `modeled: false` ("FUNDING NOT MODELED: this cost figure prices ONLY the taker fee round-trip") |
| `trading-bot/backtest/run_protocol.py:1093-1108` | `cost_components_measured["funding"]: False`, "not modeled by the engine at all" |
| `trading-bot/backtest/venue_resolver.py:133-136` | on the Kraken venue the `funding_rate` feed is dropped, `funding_modelled: False` |
| `common/portfolio_book.py`, `Book.daily` | the measured costs are fee + half the spread + slippage per coin; no funding |
So every return the workflow and the portfolio report is before funding.

**Measure** (`funding_v8.py`; `portfolio_book.Book.daily` unchanged; the position on a coin-day is the one `Book.daily`
sizes; the day's funding = position x the sum of the day's rates; the portfolio's = the mean over its coins, as its
return). The rates: Kraken Futures hourly (the venue, 2025-11-26 on, fetched 2026-12-02), else Binance's 8-hour rates
(a stand-in, 2019-09 on), else that day's median of the other coins (a coin not yet listed, and the five final coins,
whose funding is not read), else the median daily rate of every coin-day (before 2019-09: no perpetual).

`VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/funding_v8.py` (writes `funding_v8.json`)

| | Without funding (as reported today) | With funding |
|---|---|---|
| Yearly return (the live file's sizing) | 44.5 % | **41.3 %** |
| Worst fall | 17.4 % | 17.5 % |
| Sharpe | 2.15 | **2.03** |
| Funding, points a year | | **2.25** (mean absolute position 0.22 of a coin's slot) |

| Year | Return, points | Funding, points | of which long coin-days | Mean daily rate | Rates from |
|---|---|---|---|---|---|
| 2016 | 32.7 | 1.80 | 2.06 | 0.023 % | assumed (no perpetual) |
| 2017 | 88.6 | 1.51 | 1.57 | 0.023 % | assumed |
| 2018 | 19.5 | 0.23 | 0.51 | 0.023 % | assumed |
| 2019 | 26.2 | 0.88 | 1.16 | 0.023 % | assumed |
| 2020 | 73.4 | **7.28** | 7.42 | 0.063 % | Binance 80 %, assumed 20 % |
| 2021 | 51.5 | **5.97** | 6.18 | 0.094 % | Binance 84 % |
| 2022 | 3.4 | 0.08 | -0.01 | -0.003 % | Binance 75 % |
| 2023 | 50.8 | 2.12 | 2.16 | 0.016 % | Binance 79 % |
| 2024 | 60.2 | 3.24 | 3.43 | 0.033 % | Binance 79 % |
| 2025 | 0.4 | 0.71 | 0.71 | 0.007 % | Binance 71 %, Kraken 8 % |
| 2026 (to 08-31) | 0.0 | -0.01 | -0.33 | -0.015 % | Kraken 79 % |
Share of the portfolio's exposure priced on a real rate: Binance 61.7 %, Kraken 11.0 %; assumed 27.3 %.

**Reading.** The live file pays about **2.25 points a year** of funding the backtest does not count (the 2026-12-02
check found 1.2 points on v8's research sizing; the live file is sized about 2 times larger, so the cost doubles with
it). It is paid by the long side, in the rising years (2020: 7.3 points, 2021: 6.0), and near zero in the flat years.
On the need's metric (return at the accepted fall) it is a cost of about 3 points a year in every year when funding
is high. **A finding for the operator:** the backtest's costs leave out funding; every strategy's and every portfolio's
return is overstated in proportion to its net long exposure (a full long held all year at a usual 0.01 % per 8 hours pays about 11 % a year). Two consequences:
(1) a short-biased or funding-aware strategy is undervalued today, a long-biased one overvalued; (2) once funding is a
series the backtest reads (stage D), the same files let the cost be counted (`CommonPortfolioDef.apply_funding` exists,
off by default: `cost_model.yaml`), a separate change for the operator.

## Stage D: the first series made usable
(below)

## What failed, what was skipped
(below)

## Improvements for the operator's approval
(below)
