# Night of 2026-12-17, session 4: the data map (branch `night20261217-data-map`)

## For the operator's review (written 07:45 UTC; the night's record follows, unchanged in substance)

### In one table
| What | State | Measure |
|---|---|---|
| The map of every kind of data beyond a coin's price, volume and calendar | written: `common/data_map.md`, 33 series, each checked on its source | 527 checks (series x coin) on the 24 live coins; point in time measured on 3 snapshots |
| Series a backtest strategy can read (none live yet) | **7**: funding; the trade count / average trade size; the venue perpetual's liquidations, open interest and taker flow; Fear and Greed; the S&P 500 and the VIX; crypto's own implied volatility (DVOL) | each with a map row, a no-leak note, a rerun proof, a live need |
| Fetched, not usable | the Binance spot taker flow; the venue's 2020-2021 inverse-contract history | measured poor (correlation about 0.1 with the venue's own) |
| Funding as a cost | built, **off** | engine charge within 4 % of a hand sum; one worked day exact to the cent |
| Proof that what runs today is unchanged | same files on 4 v8 strategies x 2 windows, the whole branch against session 3's head | bot suite 1898 passed, 0 failed (before: 1866 passed); cards suite: the same 6 failures and 2 errors as the base, none new |
| Research runs on the new data | launched by the designer (funding, trade size) | the funding run found one defect, fixed at 07:40 (`93fdec8ce4a`) |

### The findings, the first one first
1. **The backtest counts no funding.** The live file (v8, 24 coins) would pay about **2.25 points a year** (yearly
   44.5 % -> 41.3 %, Sharpe 2.15 -> 2.03; 7.3 points in 2020, 6.0 in 2021; stage C). Every result held today is
   measured without it.
2. Kraken keeps only 12 months of its funding history: what is not saved is lost (recorder proposal, item E).
3. Before 2025-12-10 the funding history is Binance's (a declared stand-in): good on 15 of 25 coins, **poor on 10**
   (AAVE, ALGO, CRV, FIL, GRT, INJ, LDO, LTC, NEAR, ONDO); marked in `coverage.yaml` and in a funding-costed run's
   manifest.
4. A day's taker buying against selling belongs to its contract: Binance spot against the venue 0.10, the venue's old
   inverse contract against its current one about 0.1 (even in 2022). A flow find on one market does not carry to
   another.
5. On daily bars the funding feed carried only the day's last hourly rate (found by the funding run; fixed, item B).

### For the operator's approval: seven items, each approvable apart
The branch is one line of commits; an item is approved by taking its commits (in this order where one needs another).
| Item | What it does | Commits | Files | Proof | Risk |
|---|---|---|---|---|---|
| **A. The map card** | the reference of every data kind: source, coins, history, live check, point in time, state; the ranking; hosts refused | `2a2bbab233f`, `0ce169e70ea`, updates in `cfbc599ebb0` `abf5f74428b` `4ee43b41170` `01842a48d67` `6d96fff0987` `bc75d5b61f4` `161ab546c2d` `c2f756a5457` `2607662b9f0` `93fdec8ce4a` | `steps_cards/common/data_map.md`; scripts and outputs in `runs/night_20261217/data_map/` | 527 checks (`checks.csv`) | none: a card, no code |
| **B. Each series made usable** (backtest only) | the feed, its local files and data tool, its component(s), a backtest reads feed files only inside their coverage | funding `b696186f6af` (+ stand-in measure `01842a48d67`, the per-bar fix `93fdec8ce4a`); Fear and Greed `27374e32d71`; the perpetual's day `cfbc599ebb0` + `PerpBuyShareComponent` `2607662b9f0`; S&P 500 and VIX `4ee43b41170` + `bc75d5b61f4` | `trading-bot/data/` (fetchers, `feed_registry.py`, `data_manager.py`, `coverage.py`), `core/backtester.py`, `backtest/venue_resolver.py`, `tools/`, `local_data/` (about 31 MB of feed files), components, their tests and catalogue rows | per series: no-leak note and proof in "Each series made usable" below; same files on 4 strategies x 2 windows (6 reruns, the last against session 3's head) | shared code (`trading-bot/`); a strategy reading a feed now runs where it was refused; daily-only for the perpetual's and Binance's feeds; history in the choose years only for funding (stand-in), Fear and Greed, S&P/VIX, trade count |
| **C. Funding as a cost** (off) | one switch, `cost_model.yaml` `perp.funding.modeled`; on: each bar charged the venue's funding over it; the stand-in days named in the manifest | `a4a6b15eaab`, `dfb8d7c7dc6`, `7ae2f453860` (needs B's funding files and `feed_registry.py`) | `core/backtester.py`, `core/trading_bot.py`, `data/feed_registry.py`, `data/coverage.py`, `reporting/run_artifact.py`, `backtest/run_protocol.py`, `backtest/venue_resolver.py`, `config/cost_model.yaml`, `tests/test_funding_cost_venue.py` | off: same files; on: 6 windows within 4 % of a hand sum, one day exact (-0.6939 USD) | off: none. **Turning it on** is a separate decision: every past result was made without it; the fair comparison is a rerun of the 327 common records (about 76 engine-hours) |
| **D. The trade-count feed** | `trade_count` on the run's bar, from the price file's own count; `AverageTradeSizeComponent` | `6d96fff0987` | `data/fetchers/trade_count_fetcher.py`, `feed_registry.py`, the component, `tests/test_trade_count_feed.py` | counts equal the files'; a strategy reading it runs on 1d and 1h; same files | shared code; live: Kraken's OHLC gives the count (not wired) |
| **E. Keep Kraken's funding history** (a proposal, not built) | on the recorder's host a daily timer runs the capture tool (append-only) and the analytics tool | none (improvement 4 below) | would touch `deploy/kraken_recorder/` | n/a | none until built; without it every month older than 12 is lost |
| **F. "Provided" counts what a strategy is handed** | steps 1 and 2 say what a strategy reads, from `data_available.md`; market-wide feeds counted as the engine reads them; Binance's flow "fetched, not yet usable" | `a3fb89af08a` (merge of session 3's rule `762984d5b46` + the fix + rows) | `common/target_box.py`, `common/data_available.md`, `runs/night_20261217/themes/` | `available_information()` before/after (Fear and Greed, S&P, VIX False -> True); the rendered sentence below | the prompts change for every new run (more information named) |
| **G. Crypto's own implied volatility (DVOL)** | feed `dvol` (Deribit's index of bitcoin, one value a day, every coin), its data tool and file, `DvolLevelComponent` | (this morning's commit, below) | `data/fetchers/dvol_fetcher.py`, `tools/fetch_dvol.py`, `feed_registry.py`, `local_data/deribit_DVOL_BTC_1d.csv` (60 KB), the component, its tests and rows | same files on 4 v8 strategies x 2 windows; a strategy reading it runs; two fetches agree on 2,093 days | shared code; history from 2021-03-24 (the choose half: 2021 only); live not wired |

### Fetched, not usable
- **Binance spot taker volume** (`taker_buy_volume`, `taker_total_volume`): readable by a backtest, classed "none:
  fetched, not yet usable": another market's flow (0.10 with the venue's) and no known live source.
- **The venue's 2020-2021 inverse-contract history** (flow, liquidations, open interest): measured poor, not spliced.
- Listed in the map, not built: the basis (rounded), hourly versions of the daily series (too large for git), Kraken
  spot's trades with their side (about 135 hours of paging), on-chain (not point in time), Wikipedia views,
  stablecoins.

### Blocked
- **Live**: the live bot reads no feed (`live/portfolio.py` accepts the market's columns only): every series above is
  research only until the live path takes feeds (what funding needs: improvement 3).
- **Hosts refused from here** (not worked around): Binance's API (451), Bybit (403), BitMEX (403), Reddit (403),
  Yahoo (429).
- **Keys needed** (listed only, never used): Glassnode, Coinglass, CryptoCompare, Santiment.
- **On the operator's machine**: the bulk Kraken funding export (`local_data/Kraken_funding_rates/`, from 2022-03-22),
  the only good funding history for the 10 poor coins.

# The night's record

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

**Which strategies pay it** (the designer's request; `funding_v8.py`, `by_strategy`: each strategy's share of the
same positions; the column sums to the 2.25 points):
| Strategy | Funding, points a year | Worst year (points) | Share of its held coin-days net long |
|---|---|---|---|
| 001-01.a1.c1 | 0.687 | 2020 (2.2) | 100 % |
| 018-05.b1 | 0.505 | 2020 (1.65) | 100 % |
| 032-01.b1.b1.e2.d1.d1.d2 | 0.282 | 2021 (1.21) | 43 % |
| 092-01.e1.e1.e1 | 0.262 | 2020 (0.84) | 100 % |
| 031-01.g1.g1.g2.g1.d1 | 0.184 | 2021 (0.54) | 100 % |
| 067-02.b1.b1.d3 | 0.139 | 2020 (0.81) | 59 % |
| 031-01.g1 | 0.09 | 2020 (0.25) | 100 % |
| 026-03.d3.d1.d1 | 0.039 | 2020 (0.16) | 51 % |
| 011-01.b2.b2.b1.d3.b1 | 0.031 | 2020 (0.12) | 100 % |
| 031-01.g1.g1.g1.g3 | 0.028 | 2024 (0.13) | 100 % |
| 030-03.b1.b2.d1 | 0.023 | 2020 (0.06) | 100 % |
| 077-01.b1 | 0.01 | 2017 (0.07) | 100 % |
| 026-04.b2.d1.d2.d2 | -0.004 | 2026 (0.02) | 0 % |
| 074-01.b1.d2 | -0.012 | 2026 (0.11) | 0 % |
| 011-01.b2.b1.d1 | -0.016 | 2020 (0.04) | 52 % |

The two always-long strategies 001-01 and 018-05 pay half of it; the two short ones receive a little.

## Stage D: the first series made usable: the funding rate (00:45 to 02:00)
**Business definition.** A strategy on the Kraken venue (the workflow's and the live bot's) can read, at each bar's
close, the perpetual's funding rate of its coin: a rate per hour, as a share of the position (positive: longs pay
shorts). History: Kraken Futures' own hourly rates where Kraken still serves them (a rolling 12 months: from
2025-12-10), and before them a declared stand-in, the same coin's Binance USD-M rate converted to a rate per hour, from
each contract's listing (BTC 2020-01-01, most coins 2020). Each source's days are written in `coverage.yaml`.

**Session 3's layer first.** Its branch was pushed at 00:42; its design note says another series enters "through the
same registry and the same four declarations: a level known at an instant (a funding rate, an index) is a feed as
today (window 0, its delay, carry_forward)". So funding uses the existing feed `funding_rate` (its four declarations
unchanged): no second mechanism. I merged its branch into mine (`7955da6`; a merge, not a rebase, so my pushed commits
were not rewritten) and built on it.

**What was missing, measured on the code (and what was done):**
| Missing | Why it blocked | Done (file) |
|---|---|---|
| A funding file for the Kraken venue | `feed_registry` routes `kraken` to `krakenfutures`; no `krakenfutures_*` file existed (and `.gitignore` excluded them, for the 2026-01-01 seal, moved to 2027 H1 on 2026-11-18) | 48 files `local_data/krakenfutures_<SYMBOL>_funding_1h.csv` (24 MB), one per coin with a Kraken daily file; `.gitignore` rule removed with its reason |
| History before Kraken's 12 months | the choose part (2016-2021) had no funding at all | the existing tool `tools/capture_krakenfutures_funding.py` (one place) gains `--all` and `--stand-in binance`: Binance's archive before the file's first row only, append-only, its days in `coverage.yaml` with the source named |
| A backtest must not call the exchange | aux feeds still fetched missing periods from the exchange mid-run (the operator's 2026-11-18 rule covered prices only); that was why the venue dropped funding | `BaseFetcher.outside_source` (True by default; False for the whale and market fetchers, computed from local files); `BacktestEngine.load_data` sets `remote` False on a feed fetched from outside: its file only, inside its coverage, else `DataNotFetched` ("the dates were not fetched", step 4's existing label) |
| The venue dropped the feed | `venue_resolver`: `drop_feeds: ["funding_rate"]` on Kraken | `drop_feeds: []`; `funding_modelled: False` stays (funding is not a cost in the engine) |
| A component over a window | `FundingRateComponent` read the latest print only (on daily bars one hour of the day) | setting `period` (mean of the last `period` rows; default 1 = the original output), by the components step's standards |
| "Provided" | `target_box.available_information` read bar-file columns only | one rule for every feed fetched from outside: it counts when the venue does not drop it and the file the engine's own fetcher names for that venue holds a value (`feed_files`, `feed_columns`; `workflow_venue` moved there from the catalogue so both read one definition); `data_available.md` rows `funding_rate`, `fear_greed` |

Commands: `python trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400 --stand-in binance`
(48 coins, 2 without a Kraken perpetual: OCEAN, STORJ, which have the stand-in only; run here through a scratchpad
launcher pointing ccxt at this container's proxy certificate, nothing of it in the repository).

**Why this cannot leak (the note, also in `local_data/README.md` 3.3b and the component's docstring).** A funding rate
is fixed at the instant it is stamped (Kraken: the hour it applies from; at 00:16 UTC the ticker's current rate equalled
the history's 00:00 row on 3 of 3 coins; Binance: its settlement time) and its published history is not revised (two
fetches 30 minutes apart: 0 rows changed). The feed attaches to a bar the last rate stamped before the bar's close
(window 0, delay 0, carry forward); the bar decides at its close. Tested (`tests/test_funding_feed_local_read.py`): a
bar stamped T reads the rate stamped T + 30 min (known before its close T + 1 h), never the one stamped T + 1 h 30;
cutting the file after a day D changes no funding value and no forecast before D.

**How alike are the two sources** (the designer's condition 1, asked at 00:43, read at 02:00, measured at 02:03;
`funding_overlap.py`, `funding_overlap.json`). On the months both exist (2025-12-11 to 2026-11-30), the 25 portfolio
coins, Binance's rate against the sum of Kraken's hourly rates over the same 8 hours. The rule, written before
computing: a coin is a poor stand-in when the correlation is below 0.3 or the signs agree on less than 60 % of the
periods.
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

**15 good, 10 poor** (AAVE, ALGO, CRV, FIL, GRT, INJ, LDO, LTC, NEAR, ONDO). Kraken's rate is lower than Binance's on
most altcoins (GRT −2.34 against +0.07 bp per 8 hours): a long on Kraken was paid more often than on Binance. The ten
poor coins' stand-in range is marked "poor stand-in" in `coverage.yaml`'s source (readable by a test): a result on
their funding before 2025-12-10 is a low-quality proxy. The research coins of the default data: BTC, ETH, XMR, XRP, ZEC
good; LTC poor.

**Proofs** (CLAUDE.md, shared code):
1. **Same files** (`proof_same_files.py`, result `proof.json`; run after each series: `b696186`, `2a34cb0`, `cfbc599`,
   `4ee43b4`, `6d96fff`, and on the final state (closing section), the same result each time): 4 v8 strategies that read no feed (077-01 1d BTC,
   031-01 1d ETH, 018-05 1h ADA, 092-01 4h XRP), 2 windows each (2021-01, 2023-01), run by step 4's exact call in the
   base tree (`7955da6`: session 3's layer, before my change) and in mine: **every file identical** (12 to 13 per case:
   bars, trades, metrics, forecasts, configs) except the named ones: `manifest.json` (`git_sha`, `created_utc`,
   `run_id`, and `feeds.dropped`: `["funding_rate"]` before, `[]` after, the change itself), `protocol_summary.json`
   (run ids, the protocol file's path), `tradesxl.xlsx` (same cells; the zip stamps its creation time). Exit codes 0
   and 0 in all 4 cases.
2. **A strategy reading funding** (`reads_funding_1d.json`: `FundingRateComponent` `period` 7, standardised): before,
   refused (`FeedRequirementError`: the feed was dropped); after, it runs: 120 daily bars per window, a funding value
   on every bar, 40 and 36 trades (a test config: its return means nothing).
3. **The tests**, counted before (the base tree, `7955da6`) and after stage D (`b696186`); the final state's counts are
   in the closing section:
   | Suite | Before | After | Difference |
   |---|---|---|---|
   | the bot (`cd trading-bot && VENV -m pytest -q`) | 1 failed, 1,857 passed, 16 skipped | 1 failed, 1,863 passed, 16 skipped | +6 passed: the 5 new tests and the new component spec; the 1 failure is the same test in both (`test_no_generic_timedelta_warning`: `pd.Timedelta` in session 3's `data/market.py`, lines 143, 174, 209; not this session's) |
   | the cards (`VENV -m pytest -q --continue-on-collection-errors strategy_designer_v2/steps_cards`) | 6 failed, 653 passed, 2 errors | 7 failed, 652 passed, 2 errors | +1 failure: `reasoning/information/helper/test_catalogue.py` pinned the old rule ("the feed funding_rate is dropped"); its assertion now reads the new rule (a Binance funding file is not read for its venue) and passes. The 6 others and the 2 collection errors (`runs/reasoning_e2e/*_test.py`, scripts named like tests) are the same before and after |
   The 6 failures before and after (`test_pinned`, `test_portfolio_book` x2, `test_judge`, `test_part_sizing` x2) are not touched by this session's files (they fail in the base tree too).
4. **Step 4 end to end** (`04_backtest/helper/run_backtest.py` on a plan with the funding config, BTC, ETH, ADA, folds A
   to D): BTC and ETH run 17 of 24 windows, the 7 before 2020 are "not run: the dates were not fetched (run the data
   tool)"; ADA 17 of 24 (7 before its price data). Found by this run and fixed: the message named the price tools;
   a fetcher now names its own data tool (`BaseFetcher.data_tool`, `coverage.check(..., tool)`; tested).
5. **The component** (`components/builds/FundingRateComponent/answer.md`): standard checks passed; real data 41 coins
   (no final coin), 82,241 daily bars, 0 without a value once warm, 3 settings; the old class and the new give the same
   output at the default; the new setting changes it.


## Series 2: buying against selling volume (01:15 to 01:30)
The ranking's second. **Business definition:** per day, the volume of the coin bought by takers (orders that crossed
the spread to buy) and the whole volume; their share over a window says which side was the more aggressive. Our
Kraken bars carry no aggressor side (their `taker_buy_*` columns are empty: Kraken's OHLCVT archive has none) and
Kraken's own trade history takes ~135 hours to page; the coin's **Binance spot pair** (the largest spot market of
these coins) gives it from its public archive, from 2017-08 (BTC, ETH), most coins 2019-2020.
| Built | File |
|---|---|
| `TakerVolumeFetcher` (daily rows from the archive; `outside_source`: read from its file in a backtest) | `trading-bot/data/fetchers/taker_volume_fetcher.py` |
| two feeds sharing it, `taker_buy_volume`, `taker_total_volume`: window one day (so **daily bars only**: the causality guard refuses them on a shorter bar, tested), delay 0, agg `sum`, fill `none` | `data/feed_registry.py` |
| the data tool; 47 files (48 coins, one has no Binance pair), 3.6 MB, coverage recorded | `tools/fetch_taker_volume.py`; `local_data/binance_<PAIR>_taker_1d.csv` |
| `TakerBuyShareComponent` (`period`, default 1): volume-weighted share bought by takers minus one half; catalogue row, classing row (trades and the order book; flow and liquidity), build record, spec | `strategies/strategy_components.py`; `components/builds/TakerBuyShareComponent/` |
| the harness reads any stored feed through the registry's own fetcher name, aggregated and filled by its declarations (`feed_on_bars`; was a funding special case) | `tests/component_harness.py` |
Checks: standard checks passed; real data 41 coins (no final coin), 90,952 bars: no gap on 38 coins; on XMR (1,010),
OCEAN (877), STORJ (83) the gaps are exactly the days after Binance delisted the pair (data missing, rule 4; a backtest
window there is not run). **Why this cannot leak:** a day's volumes are that day's trades, final at its end; the row
stamped D holds [D, D + 1 day) and is attached only to a bar closing at or after D + 1 day.
Live: the live bot would read the same series from Binance's API, which refuses this machine (451); whether the live
host reaches it is for the operator. Provided now: price, volume, trades and the order book, derivatives, macro and
other markets, calendar.

**Measured afterwards (02:50; `taker_overlap.py`, `taker_overlap.json`): the Binance spot buy share does not stand for
the venue's own flow.** On the days both exist (2022 onward), 41 coins (no final coin), Binance's daily buy share against
the Kraken Futures perpetual's (series 3's `perp_buy_volume` over buy + sell): median correlation **0.10**, same lean on
**57 %** of days, weekly 0.09; the best BTC 0.27 (64 %), ETH 0.26 (63 %), DOGE 0.19, XRP 0.15. By funding's rule
(correlation < 0.3 or signs < 60 %) every coin is a poor stand-in. Order flow is the venue's own (different traders),
unlike funding, which arbitrage ties across venues. Consequences: (1) this series is Binance spot's flow, a reading of
the largest spot market, not the live bot's; a find on it can trade live only with Binance's own data (its API from the
live host: unknown); (2) the venue's own flow is series 3's `perp_buy_volume`/`perp_sell_volume` (from 2022), a separate
series; (3) a research run on the flow theme should be read with this (the designer's (b) for funding, the same here).

## Fear and Greed (01:31 to 01:35)
The fetcher, the feed (used one day late) and two components existed; no file. `tools/fetch_fear_greed.py` (through the
fetcher, coverage recorded) wrote `local_data/fear_greed_daily.csv`: 3,237 days, 2018-02-01 to 2026-12-16 (4 missing
days). Its `.gitignore` line (the 2026 H1 holdout, opened 2026-11-18) removed with its reason. Checked end to end
(`reads_fear_greed_1d.json`, ETH, 2021-01 and 2023-01 windows: 28 and 54 trades, a value on every bar) and **the delay
on real rows**: the bar of 2021-01-01 carries 95 (the value of 2020-12-31), the bar of 2023-01-01 carries 25 (the value
of 2022-12-31). Its classing rows existed already (I first added duplicates, then removed them).

## Series 3: the venue perpetual's day (01:35 to 01:45)
The ranking's third. **Business definition:** what the coin's Kraken Futures perpetual (`PF_<COIN>USD`, the live bot's
market) recorded each closed day: takers' buying and selling volume, the volume liquidated (positions closed by force),
and the open interest at the day's end. Kraken Futures' analytics API keeps its whole history (not a rolling window).
| Built | File |
|---|---|
| `KrakenFuturesAnalyticsFetcher` (closed days only; `outside_source`) | `data/fetchers/kraken_futures_analytics_fetcher.py` |
| four feeds: `perp_buy_volume`, `perp_sell_volume`, `liquidation_volume` (agg sum, fill none), `open_interest` (agg last, carry forward); window one day: daily bars only | `data/feed_registry.py` |
| the data tool; 48 files, 3.4 MB, from 2022-03-23 (first coins) to 2026-12-16; open interest from 2023-03-07 | `tools/fetch_kraken_futures_analytics.py` |
| `LiquidationShareComponent` (`period` 1): liquidated volume / traded volume over the window; `OpenInterestChangeComponent` (`period` 7): log change of open interest; catalogue rows, classing rows (derivatives; no direction), build records, specs | `strategies/strategy_components.py`, `components/builds/` |
**Point in time, measured** (`pit/` snapshots at 00:16, 00:46, 01:16 UTC, three coins, four series): closed hourly
buckets unchanged; the open bucket fills until its end. **Except** the API's `cvd` field: a running total counted from
the query's start (every past bucket's value changed when the query started later): left out; its buy and sell volumes
are used. The basis is left out (rounded to 0.01 %; funding carries it).
Checks: standard checks passed; real data 41 coins (no final coin): liquidation share without a value only where the
perpetual traded nothing that day (0/0: OCEAN and STORJ, delisted, and 1 to 38 days on 17 thin coins at period 1);
open interest change only where the open interest is 0 (CFX 2, PAXG 3 days). Two tests updated by the change itself:
the registry counts (`test_aux_feed_localstorage_flag`, `test_whale_footprint_fetcher`) and "every feed aggregates by
last" (`test_aux_feed_fill`: the per-day volumes sum, by design). New tests: a 2-day bar adds its two days; every daily
feed declares a one-day window (so the guard refuses it on shorter bars).

## Series 4: US equities and their fear (01:46 to 02:05; its timing corrected at 02:30)
The ranking's fifth (macro). **Business definition:** the S&P 500's daily close (US equities' level) and the VIX (the
options market's expected volatility of the S&P 500, its fear), one value per US trading day for every coin.
`MacroFetcher` (FRED, `outside_source`), feeds `sp500`, `vix` (window 0, delay 0, last, carry forward),
`tools/fetch_macro.py` (S&P 500 2,511 days from 2016-12-19, FRED keeping 10 years; VIX 2,789 days from 2016-01-04),
components `EquityMarketMoveComponent` (`period` 20: log move) and `VixLevelComponent` (`period` 1: mean level),
catalogue rows, classing rows (macro and other markets; by sign), build records, specs.
**When a value is known, and the correction.** The US close is at 21:00 UTC; FRED publishes a day's close on the next
US business day. First built with a fixed delay of 2 days, which reads a Friday's close on Sunday although FRED has it
only on Monday (the close itself was public on Friday, but a live bot reading FRED could not match the backtest).
Corrected by the rule of the night's instructions, **each value stamped with the time it became known**: a close is
stamped at 23:00 UTC of the series' next trading day (the next row's date; the observation day kept in a column
`date`), delay 0. Checked on real rows (BTC, daily): the bar of Monday 2021-01-04 (decided Tuesday 00:00 UTC) reads the
close of Thursday 2020-12-31 (3,756.07); the bars of 2021-01-01 to 01-03 read 2020-12-30's (3,732.04). Tested on the
file: every stamp is the next row's date at 23:00. Real data: 41 coins, 0 bars without a value once warm. Found on the
way: FRED drops the connection of a client announcing itself as "research-client" (urllib or requests, measured); the
fetcher uses the library's own agent.

## The trade count (the designer's lead from session 5; 02:20 to 02:35)
**The question:** the price files hold Kraken's own trade count per bar (`number_of_trades`) and `data_available.md`
counts it provided, yet step 2 refused session 5's brief 133 (volume split into trade count x average trade size).
**Measured:** a component never received it: the engine's `Candle` is open, high, low, close, volume
(`data/data_manager.py` l.213-229; `get_candle_history`), and the live fetcher sets the column to NaN
(`ccxt_fetcher.py` l.200). History: every coin and bar size holds it (daily 114,742 of 116,242 rows; hourly 2,166,843
of 2,202,615; 4-hour 566,792 of 566,792, 8,944 of them 0) except APT (no count at all). Live: Kraken spot's public OHLC
returns the count per bar (seen in the 00:09 probe), the backtest bars' own market.
**Built, by session 3's mechanism (a feed on the run's bar, `BAR`):** `TradeCountFetcher` adds up the counts of the
price file's rows inside each bar, from the file the price path reads for that bar (`coverage.data_bar`), inside its
coverage; computed, never stored. Feed `trade_count` (delay 0, last, fill none). Component `AverageTradeSizeComponent`
(`period` 1, `base_period` 30). Tests (`tests/test_trade_count_feed.py`): local feed on the run's bar; 4-hour bars add
their hours; outside coverage stops; cutting the file after D changes no count before D. End to end, ETH, daily and
hourly: a count on every bar, equal to the files' own (15,536 on 2021-01-01; 1,774 at 2021-01-01 00:00). Real data: 40
coins, 97,506 bars, 0 without a value once warm.

## Each series made usable: its proof and order (the designer's checklist, 02:30)
A series counts as usable only with all five; otherwise it is "fetched, not yet usable".
| Series (feeds) | Map row | When a value is known (no-leak note) | Rerun proof (strategies not reading it: same files; one reading it runs) | Live need | State |
|---|---|---|---|---|---|
| Funding (`funding_rate`) | yes | at its stamp: the hour it applies from (Kraken; ticker = published row, 9 of 9) or its settlement (Binance); history not revised (0 rows changed in 1 hour); a bar reads the last rate stamped before its close (tested) | yes: 4 strategies x 2 windows identical (5 runs tonight, the last on the final state); the funding config refused before, runs after; step 4: 17 of 24 windows | Kraken Futures `historicalfundingrates` each hour; give a bar the last rate stamped before its close (approval list, 3) | **usable** (10 coins' history before 2025-12-10 a poor proxy, marked) |
| Buying against selling volume (`taker_buy_volume`, `taker_total_volume`; Binance spot's flow: median correlation 0.10 with the venue's own, so a reading of another market) | yes | a day's volumes at the day's end; the row stamped D is attached only to a bar closing at or after D + 1 day (window one day; tested: a 2-day bar adds its days; refused on hourly bars) | yes (the same 4 strategies; the feeds are registered only when read) | Binance's daily klines from the live host (its API refuses this machine: unknown) | **usable in backtest**; live open |
| Fear and Greed (`fear_greed`) | yes | alternative.me stamps a day's value at 00:00 UTC of that day and publishes it at the start of the day (the 00:09 UTC probe of 2026-12-17 already had that day's value; the registry's note measured the same on 2026-09-30); the engine uses it one day later (delay 1 day; checked on real rows: the bar of 2021-01-01 reads 2020-12-31's value); whether past values were ever revised: not documented (unknown) | yes (same) and a strategy reading it runs (28 and 54 trades) | alternative.me daily | **usable** (revision unknown) |
| The perpetual's day (`perp_buy_volume`, `perp_sell_volume`, `liquidation_volume`, `open_interest`) | yes | closed daily buckets only (today's is not written); closed buckets unchanged across snapshots 30 minutes apart; the `cvd` running total left out (not point in time); window one day | yes (same) | Kraken Futures analytics, closed buckets, after 00:00 UTC | **usable** (daily) |
| S&P 500, VIX (`sp500`, `vix`) | yes | stamped at 23:00 UTC of the day FRED publishes it (the next trading day; corrected above); tested on the file | yes (same) and a strategy reading them runs (40 and 44 trades) | FRED each day | **usable** |
| Trade count (`trade_count`) | yes | the trades of the bar, done by its close (window one bar, session 3's `BAR`; cut-after-D test) | yes (same) and a strategy reading it runs on 1d and 1h (counts equal to the files') | Kraken spot OHLC's count per bar | **usable** |
Not yet usable (fetched or listed only): the basis, hourly files of the daily series, Kraken's inverse contracts'
2020-2022 history, on-chain, Wikipedia, stablecoins, implied volatility (map rows say why).

**What a check on Kraken's own 12 months alone would need** (the designer's (b)): the funding file's coverage names
the sources (`coverage.yaml`; tested), so a result can be cut at Kraken's first day (2025-12-10). But the windows after
it are few: the research windows are 4 months long and the data use's last complete window ends 2026-08; Kraken's own
history holds 2 such windows (2026-01, 2026-05), and the price files end 2026-11-26 (daily) and 2025-12-31 (hourly). So
a check on Kraken's own rates alone needs (1) the hourly price files extended past 2025-12-31 (the data tool exists for
daily bars, `extend_kraken_daily.py`; hourly needs the same), (2) months: each month the capture adds is a month of
Kraken's own history, and (3) the operator's bulk Kraken export (from 2022-03-22, on the Windows machine) would give
Kraken's own rates for 2022-2025 at once, the only good history for the 10 poor-proxy coins.

## Steps 1 and 2 read what is provided (session 3's rule merged, 03:05 to 03:15)
Session 3's commit `762984d5b46` (the prompts' data sentence derived from `data_available.md`) merged; one conflict
(`target_box.py`: session 3's version kept, with `workflow_venue` and `feed_files`, which the information catalogue
reads). Two changes here:
- **A defect fixed in the rule:** `feed_columns` read every feed under the coin's name, so the market-wide feeds (Fear
  and Greed, S&P 500, VIX, stored under their own names) counted as holding no value. It now reads them as the engine
  does (`DataManager`: under their own name when the coin's is empty). Before: `fear_greed`, `sp500`, `vix` False;
  after: True.
- **The rows** (`data_available.md`, "What a strategy can read, per information") say what tonight's feeds give: the
  number of trades (volume), the perpetual's daily taker buying and selling (trades and the order book), funding, open
  interest and liquidations (derivatives), Fear and Greed (sentiment), the S&P 500 and VIX (macro). The Binance spot
  flow (`taker_buy_volume`, `taker_total_volume`) is classed **"none: fetched, not yet usable"**: no known live source
  and another market's flow; it never renders as provided.

Provided now (`available_information()`): price, volume, trades and the order book, derivatives, sentiment and news,
macro and other markets, calendar. **The rendered sentence** (steps 1 and 2, `{{DATA_PROVIDED}}`):
> At each bar's close, a strategy on a coin reads only this: price: each bar's open, high, low and close of the coin
> it trades; volume: each bar's traded volume of the coin, and the number of trades in the bar (so the average size of
> a trade); trades and the order book: the coin's perpetual future on the venue, each day: the volume takers bought and
> the volume they sold (daily bars); derivatives: the coin's perpetual future on the venue: its funding rate each hour,
> the contracts open at each day's end, the volume liquidated each day; sentiment and news: the market's mood: the Fear
> and Greed index, one value a day, read the day after; macro and other markets: [the market's move and the coin's
> place]; the S&P 500 and the VIX at each day's close, read the next trading day; calendar: [...]. ... A strategy
> cannot read, so a theory cannot rest on: what the coin's own blockchain records; who traded (no trade one by one, no
> trader's identity); the order book; buying against selling within a day; the futures' premium over spot (basis);
> options; the news; another single coin's own bars.

Themes: `runs/night_20261217/themes/tradesize.theme.txt` (new); `flow.theme.txt` now names the venue perpetual's
flow (the Binance one is not provided). The runs are the designer's (commands sent at 03:15).

## Funding as a cost (improvement 2; 02:50 to 03:25; the designer's yes, with conditions)
**Why:** the step back of the night (the reading, below): the live file would pay about 2.25 points a year of funding
that no backtest counts. **Asked** of the designer; their yes came with conditions (own commits, proof off and on, the side that pays with one worked day, the stand-in years named in the output, the live bot's own number); built in a separate tree, then brought in as its own commits, **off by default**.

**What it is.** One switch, `cost_model.yaml` `perp.funding.modeled` (false: off, as before). When true,
`backtest/venue_resolver.py` writes `model_funding: true` into the protocol, `run_protocol.py` passes it to the engine,
and each bar is charged, at its close, the venue's funding rates in force over the bar on the position held into it
(`data/feed_registry.py` `FundingAccrual`; the hook that charges it, `apply_funding`, existed). It reads the same local
file as the funding feed (`krakenfutures_<COIN>_funding_1h.csv`), inside its coverage; any bar size. The earlier path
(Binance's 8-hour files, daily bars only) is unchanged, with its tests.

**Why this can't leak:** a row's rate is in force from its stamp, when it is published, to the next row; a bar
[T, T + bar) is charged only the rates in force before its close (the row stamped at the close goes to the next bar:
tested).

**Proofs** (`funding_cost_proof.py`, `proof_same_files.py`):

| Case | Window | Return without (pts) | With funding | Funding paid | By hand |
|---|---|---|---|---|---|
| 031-01 1d ETH | 2021-01 | -4.34 | -5.49 | 1.15 | 1.16 |
| 031-01 1d ETH | 2023-01 | 3.79 | 3.41 | 0.38 | 0.38 |
| 018-05 1h ADA | 2021-01 | 84.15 | 76.55 | 7.60 | 7.72 |
| 018-05 1h ADA | 2023-01 | 56.80 | 54.54 | 2.25 | 2.30 |
| 092-01 4h XRP | 2021-01 | 51.18 | 46.30 | 4.88 | 5.07 |
| 092-01 4h XRP | 2023-01 | -23.76 | -24.04 | 0.28 | 0.28 |
| 077-01 1d BTC | both | 0 (never in a position) | 0 | 0 | 0 |

- "By hand": the same funding summed from the run without it (position held into each bar x the file's hourly rates
  over the bar, each payment grown by the book's return to the end); the engine's charge agrees within 4 %.
- The four months of 2021 cost a 1-hour ADA strategy 7.6 points, a 4-hour XRP one 4.9: the same order as stage C's
  2020-2021 numbers. Every v8 strategy here is long when it holds, so funding is a cost; a short would receive it.
- Off (the switch as it is): same files on the 4 strategies x 2 windows, rerun on the final code (`proof.json`, against
  `a3fb89af08a`, the commit before); the tests: see the final state. On: the same numbers on the final code.

**Which side pays (the engine's sign, `execution/portfolio_info.py` `apply_funding`):** cash flow = - side x position
value x the rates over the bar; a positive rate takes from a long and gives to a short. **One worked day** (031-01, ETH,
daily bars, 2021-01-02): the strategy went long at the close of 2021-01-01 at 0.35574 of 999.80 USD, 0.48665 ETH at
730.85; at the close of 2021-01-02 (775.01) the position is worth 377.16 USD. The file's rates that day are the
stand-in's three 8-hour rates, 0.025572 %, 0.049233 %, 0.109186 % (stored per hour: / 8), 0.183991 % in all. Charge:
-(+1) x 377.16 x 0.00183991 = **-0.6939 USD**. The two runs' values that evening: 1021.2949 without, 1020.6010 with:
**0.6939 apart**.

**The stand-in years, named in the output:** a funding-costed run's `manifest.json` gets a `funding_cost.sources`
block: per coin, the funding file's sources over the run (`data/coverage.py` `sources`): e.g. ETH in 2021-01 to 04:
"Binance USD-M perpetual ETHUSDT ... (a stand-in before Kraken's own history)"; from 2025-12-10 Kraken's own; the 10
poor coins' stand-in marked "POOR STAND-IN" as in the feed's coverage. Off: no block, the manifest unchanged.

**The live bot's own accounting:** no record of funding paid since 2026-12-09 is in the repository: the live run's
session files stay on the host (`live_preparation/02_records.md`: only the portfolio copies and `summary.md` are
committed) and "funding paid per coin (from Kraken's account log)" is parked there. A real number needs that log
from the host.

**Not done:** the earlier path (Binance's 8-hour files, daily bars) is kept as it was rather than folded into this one
rule (its 5 test files assert its daily-only guard); folding it is a small later change.

## The venue's 2020-2021 perpetual history, and the venue's own flow (03:25 to 03:55)
**Why:** the need is judged on years not used to choose; the venue's flow, liquidations and open interest start in
2022-03 (check half only). Kraken Futures' older inverse perpetuals (`PI_<COIN>USD`) hold them from 2020-02-26 on BTC,
ETH, LTC, XRP and BCH: the only venue history in the choose years.
**Measured before any splice** (`inverse_overlap.py`, the funding stand-in's rule: poor below 0.3 correlation or 60 %
same sign), against the current contracts on the days both exist: daily buy share correlation 0.07 to 0.11, same sign
56 to 59 %; liquidation share 0.02 to 0.17; open interest change -0.01 to 0.10: **poor on every coin and measure**. By
year, already in 2022 when the inverse was still large (BTC: 40 M USD a day; 256 M in 2021, 2 M in 2025): buy share
0.06 on BTC, 0.06 on ETH: not a thin-market effect. **Not spliced** (map card, "The venue's older inverse contracts").
A finding for the research: a day's aggressor share belongs to its contract (two contracts of one venue agree at about
0.1, Binance spot and the venue at 0.10): a flow finding on one market does not carry to another.

**The venue's own flow made readable:** the flow theme now names the venue perpetual's flow, and no component read
it. `PerpBuyShareComponent` (the buyers' share of the perpetual's taker volume over `period` days, minus one half; the
same measure as `TakerBuyShareComponent`, on the live bot's own market), by the components step's standards: catalogue
row (196 classes), classing row, build record, INDEX line, spec; standard checks passed (172 of 172 in
`test_built_components.py`); real data on 41 coins as LiquidationShareComponent (gaps only on days the perpetual had no
volume); on 5 coins at the default: median -0.02, 5th to 95th percentile -0.35 to +0.32. A strategy reading it runs
(`reads_perp_flow_1d.json`, BTC and ETH, 2023-01 and 2024-05: 79, 65, 82, 69 trades, the perpetual's feeds registered).
The Binance row of the catalogue now says its feed is not provided and names this class.
**Proof of the branch as it stands** (03:55, `proof.json`): against session 3's head `762984d5b46` (without this
branch), the same 4 v8 strategies x 2 windows give the same files (the only key apart: `feeds.dropped`, the change
itself); the funding-reading config was refused there (`FeedRequirementError`: the venue dropped the feed) and runs here.

## The funding a bar reads: summed over the bar (07:15 to 07:40; a defect found by the funding run)
**Found by** the designer's funding run (`n1217_funding_run`: 6 of its first 7 ideas stopped at step 3): on daily bars
the funding feed carried only each day's **last hourly rate** (FEED_AGG 'last'), so no plan could read a day's funding
paid. **The rule, for any feed of a rate that accrues, any bar size:** a bar [T, T + bar) reads the rates in force
during it, summed, each weighted by the share of its period it held there (`data/data_manager.py` `accrue_on_grid`,
FEED_AGG `'accrue'`; the same rule as funding as a cost). A rate stamped at the bar's close belongs to the next bar
(the same choice as the cost). So an hourly bar keeps its hour's rate (one row, weight 1: unchanged), a daily bar reads
the day's funding, a stand-in's 8-hour rows count 8 hours each.
**Why this can't leak:** a rate is published at its stamp; a bar sums only rates in force before its close.
**Proofs:** on BTC's real file, the hourly values equal the file's rows exactly on Kraken's own 8,397 hours, and each
day's value equals the sum of its 24 hourly values (to 1e-18, 2,543 days); a test of the rule (hourly unchanged, the
day = its hours, the stand-in day = its three 8-hour rates, the row at the close goes to the next bar, a 4-hour bar
takes 4 of a stand-in row's 8 hours); the no-lookahead test rewritten to the rule (a bar between two off-hour rows
holds half of each; nothing stamped at or after its close). Same files: the 4 v8 strategies x 2 windows against
`2607662b9f0`; **a strategy reading funding on 1h bars: identical files** (BTC, 2021-01 and 2023-01); on 1d bars it
changes, as intended. `FundingRateComponent`: `period` N is now the mean of N bars' funding; measured (12 portfolio
coins, 2020-2026, bp, before its sign flip): 1h median +0.13 (5th to 95th percentile -0.23 to +0.69), 1d median +2.5
(-4.3 to +16.0), written in its catalogue row so step 3 sets thresholds the measure reaches.
**Noted from the run, nothing fixed tonight:** its 12 research coins hold 6 of the 10 poor-proxy coins (their funding
before 2025-12-10 is Binance's, a poor stand-in: the map's table); 2 ideas were untestable because their outcome is the
coin against the market (session 3's topic 76).

## Crypto's own implied volatility (DVOL; 07:45 to 08:05; rank 7, the last ranked series that is point in time)
Deribit's DVOL of bitcoin (public API, no key): the options market's expected volatility of bitcoin over 30 days,
percent a year; the crypto counterpart of the VIX, read as a market-wide value for every coin (only BTC and ETH have
an index; on-chain, rank 6, is left out: revised). **Point in time:** a daily candle's close equals the index's value
at the next midnight (measured on 2026-12-10: 73.31, the 2026-12-11 00:00 hourly open), so each row is stamped at its
day's end; the current day is not written; two fetches gave the same 2,093 days (0 changed). **Why this can't leak:**
a value is the index's at its stamp; the first bar starting at or after the stamp reads it (on daily bars, day D reads
the value at D's start; one bar later than the earliest possible, never earlier). **Built:** `DvolFetcher`,
`tools/fetch_dvol.py`, feed `dvol` (window 0, delay 0, `last`, carried forward), `local_data/deribit_DVOL_BTC_1d.csv`
(2021-03-25 to 2026-12-16), coverage recorded, README 3.3f; `DvolLevelComponent` by the components step's standards
(197 classes; standard checks passed; real data on 41 coins: a value on every bar once warm; on 5 coins 5th
percentile 36, median 54, 95th 91). **Proofs:** a strategy reading it runs (`reads_dvol_1d.json`, BTC and ETH,
2021-09 and 2024-05: 1, 6, 1, 5 trades, the feed registered); same files on the 4 v8 strategies x 2 windows against
`e88b741377e` (the commit before). **Live need:** Deribit's public
`get_volatility_index_data` each day after 00:00 UTC (not wired: the live bot reads no feed).

## What failed, what was skipped
- **Failed and fixed during the night:** the full source check hung on one host (FRED answered Python's client in over
  45 s; fetched with curl instead, in parallel); the capture tool's first run used a 366-day window and missed 6 days of
  Kraken's own rates (rerun with 400 days on an empty cache; an existing cache now only appends); its archive downloads
  were sequential (6 coins in 10 minutes; now 8 at a time); my first no-lookahead test expected the wrong rule (a bar
  decides at its close, so it reads the rate stamped 30 minutes after its start; corrected, not a leak); the "not
  fetched" message named the price tools (each fetcher now names its data tool); a test of mine used 2-day bars off the
  engine's grid; I added duplicate classing rows for two classes that had rows (removed).
- **Not reachable from here** (listed in the map, not worked around): Binance's, Bybit's and BitMEX's APIs (451, 403),
  Reddit (403), Yahoo (429), every keyed source (Glassnode, Coinglass, CryptoCompare, Santiment).
- **Skipped, with the reason:** the Kraken Futures basis (rounded to 0.01 %, funding carries it); the 2020-2022 history
  of Kraken's 5 inverse perpetuals (other contract units; a conversion is a separate build); the venue's own aggressor
  share as a component (the same measure as `TakerBuyShareComponent` on another source: a setting would switch its feeds,
  which the components harness reads per class: a harness change, not done tonight); hourly files of the daily series
  (about 150 MB a series: too large for git; the tools can write them to a folder outside git); Kraken spot's own trade
  history with its side (about 135 hours of paging); on-chain series (Coin Metrics: not point in time).
- **Untested:** the live side of every new series (the live bot reads no feed); a research run on any of them (the
  designer launches it); whether the live host reaches Binance's API.
- **The final coins:** their files were written by the data tools like the price files (the tools cover every coin with
  a Kraken bar file), but no value of theirs was read: every measure and check tonight left them out (XLM, SOL, DASH,
  UNI, LINK, FET, SHIB).

## Improvements for the operator's approval (each with its measure)
1. **Merge the feed layer for other data** (this branch, after session 3's): a backtest reads feed files only, inside
   their coverage; the Kraken venue drops no feed; six feeds' files and tools; four components. Proof: same files on 4
   strategies x 2 windows, the tests as before (stage D). It extends the operator's 2026-11-18 rule (a backtest reads
   local files only) from prices to feeds.
2. **Count funding as a cost (built, OFF; its own commits `a4a6b15eaab` and `dfb8d7c7dc6`, separable from the feeds;
   section "Funding as a cost" above).** The live file would pay 2.25 points a year that no measure counts (stage C;
   7.3 in 2020). The decision asked: **turn it on** (`trading-bot/config/cost_model.yaml`, `perp.funding.modeled:
   true`). What it changes: every result held today was measured without funding, so a result made after the switch
   is not comparable with one made before; the honest comparison is a rerun of the common records with it on (327
   records, about 76 engine-hours as their index recorded them; the funding adds no measurable engine time: 23 s
   either way on the 1-hour ADA case). The measure: the portfolio's yearly return and worst fall, with and without.
3. **The live bot reads feeds** (session 3 designs the live path for the market; not built). Until then a find on
   these series can be researched, not traded. **What funding needs live, exactly:**
   - the source: Kraken Futures' public `historicalfundingrates?symbol=PF_<COIN>USD` (or `tickers`, one call for all
     coins: `relativeFundingRate` is the current hour's rate; checked 9 of 9 times equal to the published row of the
     hour), no key, each hour after the hour starts;
   - **the rule that keeps live identical to the backtest:** in the backtest a bar reads the last rate stamped before
     its close; at the close of the hourly bar [T, T + 1 h) Kraken has just published the rate stamped T + 1 h (the
     next hour's), which the backtest gives to the next bar. So the live bot gives a bar the last published rate
     stamped before the bar's close (the row T), never the one stamped at the close;
   - the path: session 3's, built tonight for the market (merged here at `2bbe5a3`): `live/instance.py` registers
     the feeds its strategy reads; the run pushes a feed's rows each hour (`DataManager.push_feed_rows`), and
     `_attach_aux_columns` joins them to the bar by the same transform and causality guard as the backtest
     (`_feed_on_grid`). For funding, three additions: (1) `live/portfolio.py` accepts `funding_rate` (today it accepts
     the market's columns only and still refuses funding: `test_live_market.py`); (2) each hour the run fetches the
     traded coins' new rates (`historicalfundingrates`, one call a coin, or `tickers`, one call) and pushes the rows
     stamped before the hour that just ended, recorded beside the candles (`live_runs/<NAME>/`) for the replay; (3)
     the warm-up rows come from `local_data`'s file (the same rows the backtest read);
   - the others: the perpetual's day (`fetch_kraken_futures_analytics`'s API: closed daily buckets, at once after
     00:00 UTC), Fear and Greed (daily, used one day late), the S&P 500 and VIX (FRED, two days late); the taker volume
     needs Binance's API from the live host (unknown: this machine gets 451).
4. **Keep Kraken's funding history** (it keeps 12 months; what is not saved is lost). Proposal, not built in `deploy/`:
   on the recorder's host (`deploy/kraken_recorder/`, which already runs unattended for months), a daily timer runs
   `python trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 400` (append-only; one call per
   coin; about 10 s each) and `tools/fetch_kraken_futures_analytics.py`, and the files are brought back like the
   recorder's shards (`retrieval_command.sh`). Saved tonight: Kraken's 12 months for 48 coins (`local_data`), and the
   2026-12-02 fetch (`live_preparation/funding/data/kraken`, from 2025-11-26) keeps 14 more days for 25 coins.
   Optionally copy the operator's bulk Kraken funding export (`local_data/Kraken_funding_rates/`, from 2022-03-22, on
   the Windows machine) to replace the Binance stand-in for 2022-2025: on the 10 coins where Binance is a poor
   stand-in it is the only good history.
5. **Step 1's prompt and the idea definition** (`01_brief/helper/system_prompt.md` line 3, `common/idea_definition.md`
   lines 8-9) say a theory is about price and volume: derive that sentence from `data_available.md`'s "provided" list,
   so a theme on funding or flow is not turned into a price idea (session 3 needs the same for the market).
6. **The trade count** (the designer's lead from session 5): the bar files hold Kraken's own count per bar
   (`number_of_trades`, every coin and bar size but APT), but no component can read it (the engine's candles are OHLCV
   only, `data_manager.py` `Candle`; the live fetcher sets it NaN), while `data_available.md` counts it "provided":
   "provided" should mean handed to a strategy. Made readable as a feed on the run's bar (session 3's `BAR`; stage below).
7. **The cards suite's 6 failures and 2 collection errors** exist on the base branch (`test_pinned`,
   `test_portfolio_book` x2, `test_judge`, `test_part_sizing` x2; `runs/reasoning_e2e/*_test.py` collected as tests):
   not this session's; listed so they are not taken for this branch's.

## The reading (written at the end of the night)
**Expected before the night** (`NIGHT_20261217_RUN.md`, session 4): "the map written with checks really made; one
source ready or none". **What happened:** the map is written with every row checked on its source (527 checks on the 24
live coins, point in time measured on three snapshots); **six series are readable by a strategy in the backtest**
(funding; buying against selling volume on Binance spot; Fear and Greed; the venue perpetual's liquidations, open
interest and flow; the S&P 500 and the VIX; the trade count), each with its no-leak note, its proof and its live need;
**none is readable live yet** (the live bot reads only the market's columns, session 3's). Two findings for the
operator beyond the data: the backtest counts no funding (the live file would pay about 2.25 points a year, 7 in
2020), and two stand-ins are only partly the venue's series (funding: 10 of 25 coins poor; order flow: a different
market altogether).

**Against the need** ("a higher yearly return at the accepted worst fall, on years not used to choose"): nothing tonight
raises the portfolio's return by itself; it makes testable the kinds of idea the portfolio lacks (carry, forced flow,
crowding, market risk appetite, trade size), with history in the choose part for funding (2020-2021), the Binance flow
(2017 on), Fear and Greed (2018 on), the S&P 500 and VIX (2016-12 on) and the trade count (each pair's start); the
venue's liquidations and open interest start in 2022-2023 (check half only). Which two first, for v8: funding and the
average trade size (the designer's message of 02:30). The research runs on them are the designer's.

**The step back (what one change would a practitioner make next?):** count funding as a cost (improvement 2): it is
the only item of the night that changes every result already held, and it needs no new data.

**Final state** (branch `night20261217-data-map`, 07:40 UTC): code at `93fdec8ce4a`, pushed. The bot's suite: **1898
passed, 0 failed** (session 3's head `3fa0a58`: 1866 passed). The cards' suite: 6 failed, 657 passed, 2 collection
errors, **the same tests as on session 3's head `762984d5b46`** (improvement 7), none of this branch's. The container
was paused from about 04:02 to 07:14 UTC (the account's usage limit stopped every session; a test run died with it;
rerun). A report went to the designer at 07:40; the designer then moved the end to 10:00 UTC (the operator asked to
continue), with the review section at the top of this record.
Not done: the DVOL feed (Deribit, BTC's implied volatility, rank 7) was prepared outside the repository and not
built; the funding cost's Binance daily path is not folded into the one rule.

