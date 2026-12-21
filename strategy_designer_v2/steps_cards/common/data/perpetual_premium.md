# The perpetual's premium over the coin's spot price (basis)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c08_basis.py` (this card's), session D's `cross_venue_oi_basis.py` (2026-12-18), the
map's checks (2026-12-17). The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How far the price of a coin's perpetual sits above (or below) the coin's spot price at a moment, as a share of the spot price: positive when traders pay more to hold the coin through the perpetual than outright. | the exchange's mark price of the perpetual against its index (the spot price it tracks), both published by Kraken Futures |
| **Why it could matter** | A high premium is eager, leveraged buyers paying up (the funding rate then charges them for it); it closes when they leave, often with a fall; a discount shows the opposite crowding. | (the reasoning; no measure) |
| **Scope** | One value per coin and per moment. | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | B1 (2026-12-21) |
| **Time coverage** | Mark and index daily candles **from each contract's opening** (2022-03-22 on 13 coins, 2022-06/07/08 on 9, LDO 2023-03-08, INJ 2023-04-05, final SHIB 2023-05-30) to 2026-12-20, **0 days missing** on every coin. The old inverse contracts' mark and index from 2021-07 (5 coins, not measured further). **None in the choose years 2016-2021.** | B1 (rule: the days missing between the first and last candle) |
| **History source** | **Kraken Futures' chart candles** of the mark price and of the index (`charts/v1/{mark,spot}/<CONTRACT>/<size>`, free, no key; 1 minute to 1 day). Its analytics `future-basis` (daily, hourly) is **too coarse** (below). | read 2026-12-18 and 2026-12-21 |
| **Live source** | The same candles (the current one forming until its close). | |
| **Frequency** | Any bar size (candles of 1 minute to 1 day). | |
| **Refresh time** | A closed candle at once after its close (the map, 2026-12-17: "the current bucket fills until its close"); its exact second not measured. | the map |
| **Revisions** | **None found: 0 of 112,294 hourly closes** (mark and index, 7 coins, 2026-01-01 to 2026-12-01) differ between the fetch of 2026-12-18 and a new one (2026-12-21). | B2 (rule: revised when a close differs by more than 1e-9 of it) |
| **Stand-in** | **It carries** (a trader earns when two venues' premiums differ: buy the cheap perpetual, sell the dear one). Measured: Bitfinex's perpetual's premium against Kraken's, daily, 2026-01 to 2026-11, 7 coins: correlation **0.38 to 0.66 on 6 of 7** (LTC 0.59, DOT 0.62, XRP 0.66), same sign 69 % to 79 %; **BTC 0.10** (the most tightly arbitraged: its premium barely moves and each venue's index makes most of what is left). Other venues' history: Binance's premium index (2020-01), Bitfinex (2019-08), Bybit (2019-10 to 2020-03 only): not measured against Kraken over those years (our market did not exist). | `cross_venue_oi_basis.py` (2026-12-18; rule: poor below 0.3 correlation or 60 % same sign; prediction written before) |
| **Quality** | The ready-made daily premium (`future-basis`) is **rounded to 0.01 %**: over 377 days (2025-12 to 2026-12), exactly 0 on 27 (GRT) to 222 (ETH) days, 216 on BTC, and only 10 (BTC) to 54 (GRT) distinct values: it hides most of the movement. The candles' premium (mark over index) keeps the full precision. | B3 (rule: the days at exactly 0 and the distinct values) |
| **Why it can't leak** | A candle's close is known when the candle closes; the bot reads the premium of closed candles only. No revision was found. | from the refresh time and the revisions above |
