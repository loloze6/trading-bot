# Positions open on the perpetual (open interest, and its change)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c05_perp_day.py` (this card's), session D's `cross_venue_oi_basis.py` (2026-12-18).
The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many contracts of a coin's perpetual are open at a moment (every open long is matched by an open short), in coins; its change says whether positions are being opened (new money, new leverage) or closed. | the exchange's own count of open contracts (Kraken Futures analytics `open-interest`, the bucket's close) |
| **Why it could matter** | Rising open interest with a rising price is new leverage joining; a large open interest is fuel for a squeeze when one side is forced out; a falling one is leverage leaving. | (the reasoning; no measure) |
| **Scope** | One value per coin and per moment (the end of each period). | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | P1 (2026-12-21) |
| **Time coverage** | **From 2023-03-07** on 21 coins (LDO 2023-03-08, INJ 2023-04-05, final SHIB 2023-05-31), to 2026-12-16; **0 days missing**, 0 days at 0. **None in the choose years 2016-2021** (the venue's counts start a year after its market opened). | P1 (rule: the days missing between the first and last day) |
| **History source** | **Kraken Futures analytics** `open-interest` (free, no key; hourly and daily buckets with open, high, low, close). cryptohftdata.com (each update, from 2025-06-28; free; internal use only). | read 2026-12-17/18 |
| **Live source** | Kraken Futures analytics, hourly buckets (the current one filling until it closes). | |
| **Frequency** | Hourly buckets (the value at each bucket's end). | |
| **Refresh time** | A closed bucket is served at once after it ends (the day at 00:00 UTC). | C (2026-12-18) |
| **Revisions** | **None found: 0 of 26,209 stored days** (19 coins) differ from a new call (2026-12-21; stored 2026-12-17). | P2 (rule: revised when they differ by more than 1e-6 of the stored value) |
| **Stand-in** | **Does not carry** (each venue's positions open and close on their own; no trader earns when two venues' open interests differ). Measured: Bitfinex's perpetual's daily change against Kraken's, 2026-01 to 2026-11, 7 coins: correlation **-0.06 to 0.13, poor on 7 of 7** (predicted before computing). Binance's open interest (from 2020-09 on BTC, 2021-12 on most) and Bitfinex's (2019-08): not used. | `cross_venue_oi_basis.py` (2026-12-18; rule: poor below 0.3 correlation or 60 % same sign) |
| **Quality** | A second source: cryptohftdata.com's record of BTC's open interest equalled Kraken's own hourly bucket (open 2,966.7417, close 2,920.7424) on the hour checked (2026-12-16 12:00). | session D's sample (2026-12-17) |
| **Why it can't leak** | The value at a bucket's end is known when the bucket closes; the bot reads closed buckets only. No revision was found. | from the refresh time and the revisions above |
