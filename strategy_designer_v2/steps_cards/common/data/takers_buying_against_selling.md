# Takers' buying against selling (who crosses the spread, on one market)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c05_perp_day.py` (this card's), session D's `perp_flow_stand_in.py` (2026-12-18),
session C's `spot_flow_sample.py` (2026-12-18), the map's `inverse_overlap.py` and `taker_overlap.py` (2026-12-17). The
five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | Over a period, how much of a coin was bought by traders who took the sellers' resting orders (buyers in a hurry), against how much was sold by traders who took the buyers' orders: the share of the traded volume that was bought aggressively. **On one market**: our perpetual's takers are one crowd, another exchange's are another. | the exchange's own split of each trade by the side that crossed the spread (Kraken Futures analytics: buy and sell volume) |
| **Why it could matter** | Buyers in a hurry push the price up; a day where takers mostly buy shows pressure that can carry on (flow) or exhaust (reversal). | (the reasoning; no measure) |
| **Scope** | One value per coin and per period, on one market. | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | P1 (2026-12-21) |
| **Time coverage** | **Our perpetual: from each contract's opening**: 2022-03-23 (ADA, ATOM, AVAX, BCH, BTC, DOT, ETH, FIL, LTC, XRP; final SOL, UNI, LINK), 2022-06 (AAVE, CRV, DOGE, NEAR, TRX), 2022-07 (ALGO; final XLM), 2022-08-17 (GRT), 2023-03-08 (LDO), 2023-04-05 (INJ), 2023-05-31 (final SHIB); to 2026-12-16; **0 days missing**; days with no taker buying at all: 0 on 11 coins, 1 to 15 on 8 (TRX 15, GRT 9). **None in the choose years 2016-2021**: the market did not exist. The old inverse BTC contract's every execution from 2021-05-27, and 5 coins' old inverse contracts from 2020-02-26 (measured a poor stand-in, below). | P1 (rule: the days missing between the first and last day; the days at exactly 0) |
| **History source** | **Kraken Futures analytics** (`cvd`: the day's or hour's buy and sell volume; free, no key; its `cvd` running total depends on the query's start and is not used). **Kraken Futures' market history** (every execution with its maker and taker order, from the contract's first fill; free, paged 1,000 a call). cryptohftdata.com (every trade with its side, from 2025-06-28; free; internal use only). | read 2026-12-17/18 |
| **Live source** | Kraken Futures analytics (hourly buckets, the current one filling until it closes) or the market history (each execution at once). | C (2026-12-18) |
| **Frequency** | Any period: hourly buckets (analytics), every trade (market history). | |
| **Refresh time** | A closed day's bucket is served **at once after 00:00 UTC**, the current day's while it forms; the hour's likewise. | C (2026-12-18) |
| **Revisions** | **None found: 0 of 31,438 stored days** (buy and sell volume, 19 coins) differ from a new call (2026-12-21; stored 2026-12-17). | P2 (rule: revised when they differ by more than 1e-6 of the stored value) |
| **Stand-in** | **None carries** (no trader earns when two markets' buy shares differ: each counts its own crowd). Measured against our perpetual's own, rule fixed before (poor below 0.3 correlation or 60 % same lean): Binance spot, median **0.10** (2026-12-17); Binance's perpetual, median **0.175, poor on 17 of 19** (BTC 0.43, ETH 0.46 pass; 2026-12-18); Kraken spot, 120 random hours: BTC 0.35, ETH 0.20, XRP 0.11, ADA 0.00 (C, 2026-12-18); Kraken's old inverse contracts (2020-2022): 0.07 to 0.11 on 4 coins (2026-12-17). Bybit's perpetual trades with their side (from 2019-10): not measured. **So the choose years have no history of our market's flow.** | the scripts named above |
| **Quality** | A second source: cryptohftdata.com's trades of BTC's perpetual summed to Kraken's own buy and sell volume exactly on the hour checked (2026-12-16 12:00: 408.0781 bought, 180.027 sold). | session D's sample (2026-12-17) |
| **Why it can't leak** | A day's (or hour's) buy and sell volume is final when the period closes; the bot reads the closed period only, never the bucket still filling. No revision was found, so a past day reads what was known then. | from the refresh time and the revisions above |
