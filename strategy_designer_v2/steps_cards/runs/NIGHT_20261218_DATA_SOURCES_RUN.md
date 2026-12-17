# Night 2026-12-18, session D: free data sources

**THE NEED (the night's, re-read at each stage):** "Make the live trading (the portfolio and its coins) stronger: a
higher yearly return at the accepted worst fall, on years not used to choose."
**This session's own need:** know what data exists for free, on the web, that a trading strategy on crypto perpetual
futures could read, each source really checked, so that the next data work goes to the right source first.

## State (updated at each stage)
- **Done:** stage 1 (cryptohftdata.com read and sampled; reported to "@parent").
- **Running:** nothing.
- **Next:** stage 2, kind by kind (a first reachability probe of 42 hosts done, not yet written).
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
