# Positions closed by force (liquidations)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c05_perp_day.py` (this card's), session C's revision check (2026-12-18), the map's
`inverse_overlap.py` (2026-12-17). The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much of a coin's perpetual positions the exchange closed by force over a period because their owners' margin ran out, in coins: losing leveraged traders made to sell (longs) or to buy (shorts) at the market. | the exchange's own count (Kraken Futures analytics `liquidation-volume`) |
| **Why it could matter** | Forced sales push the price further and can feed on themselves (a cascade); once the weak hands are gone the move often ends: a reversal after a large liquidation day. | (the reasoning; no measure) |
| **Scope** | One value per coin and per period. | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | P1 (2026-12-21) |
| **Time coverage** | **From each contract's opening** (2022-03-23 to 2023-05-31, as the takers' card), to 2026-12-16, **0 days missing**. **Many days have no liquidation at all**: BTC 22, ETH 19 days at 0, but TRX 1,033 of 1,641, GRT 999 of 1,583, ALGO 881, LDO 840 (a liquidation is a rare event on the smaller coins). Before 2022: 5 coins' old inverse contracts from 2020-02-26 (a poor stand-in, below). | P1 (rule: the days missing between the first and last day; the days at exactly 0) |
| **History source** | **Kraken Futures analytics** `liquidation-volume` (free, no key; hourly and daily buckets); Kraken Futures' market history (each forced execution, order type "Liquidation", from 2022-03-23); cryptohftdata.com (from 2025-06-28; it misses some, below). | read 2026-12-17/18 |
| **Live source** | Kraken Futures analytics, hourly buckets; or the market history, each execution at once. | |
| **Frequency** | Hourly buckets (or each forced execution). | |
| **Refresh time** | A closed bucket at once after it ends. | C (2026-12-18) |
| **Revisions** | **7 of 31,438 stored days differ** from a new call (19 coins, 2026-12-21), **all on 2026-03-27** (ATOM, AVAX, CRV, DOGE, LDO, NEAR, XRP); session C found the same day on 2026-12-18 (BTC, LDO, NEAR, XRP): the API gives that day a different daily value depending on where the query starts (BTC: 3.86, 7.72 or 7.70), the sum of its 24 hourly buckets being 7.72. One inconsistent day of the source, not a revision of history; a day built from its hourly buckets avoids it. | P2 (rule: differ by more than 1e-6 of the stored value); C |
| **Stand-in** | **Does not carry in amount** (each venue liquidates its own leverage), though large days coincide with large price moves everywhere. Measured: Kraken's old inverse contracts against the current ones, the liquidation share of the day, 2022 on: BTC 0.17, ETH 0.12, LTC 0.02, XRP 0.07, poor on 4 of 4. Other venues' history: Binance's snapshots 2023-06 to 2024-10 only; BitMEX's: **not measured: www.bitmex.com refused (403)**. | `inverse_overlap.py` (2026-12-17; rule: poor below 0.3 correlation or 60 % same sign) |
| **Quality** | A second source **misses some**: on BTC's hour 2026-12-16 12:00, cryptohftdata.com recorded 1 liquidation of 0.0152 BTC, Kraken's own bucket 0.02 BTC. | session D's sample (2026-12-17) |
| **Why it can't leak** | A closed bucket holds the forced closures of its period, final when it closes; the bot reads closed buckets only (built from hourly buckets, which avoids the one inconsistent day). | from the refresh time and the revisions above |
