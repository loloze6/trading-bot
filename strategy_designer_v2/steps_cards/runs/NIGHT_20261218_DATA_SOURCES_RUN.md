# Night 2026-12-18, session D: free data sources

**THE NEED (the night's, re-read at each stage):** "Make the live trading (the portfolio and its coins) stronger: a
higher yearly return at the accepted worst fall, on years not used to choose."
**This session's own need:** know what data exists for free, on the web, that a trading strategy on crypto perpetual
futures could read, each source really checked, so that the next data work goes to the right source first.

## State (updated at each stage)
- **Done:** stage 1 in progress (cryptohftdata.com read and sampled).
- **Running:** a coin-by-coin probe of cryptohftdata.com's Kraken Futures files (24 coins, 4 data types, 2 hours).
- **Next:** stage 1's five-line report to "@parent"; stage 2, kind by kind.
- **Commit:** (this file's first commit).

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

## Stage 1. cryptohftdata.com
(in progress)
