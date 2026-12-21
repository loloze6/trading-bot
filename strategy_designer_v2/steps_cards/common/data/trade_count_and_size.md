# How many trades, and how large

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c02_trade_count.py` (this card's), session C's `trade_count_quality.py`,
`trade_count_venue.py`, `live_probe/trade_count_probe.py` (`runs/night_20261218/data_mechanism/`, 2026-12-18). The five
final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many separate trades made a period's volume, and so how large the average trade was (the volume divided by the count): many small trades (a crowd of small traders) against few large ones (fewer, larger players). | the exchange's definition: the number of trades in a candle (Kraken's `count`) |
| **Why it could matter** | The same volume means different things when made by a crowd or by a few large players: a crowd arriving often marks late, emotional moves; large trades can mark informed or forced flow. | (the reasoning; no measure) |
| **Scope** | One value per coin and per bar (any bar size). | |
| **Coin coverage** | **24 of 24** live coins, on **Kraken spot** (the market of the bot's own price bars). On **our perpetual** (Kraken Futures), its own count: 24 of 24 from each contract's opening. | C02 (2026-12-21); C (2026-12-18) |
| **Time coverage** | Kraken spot, from each pair's first trade: BTC 2013-10-06, LTC 2013-10-24, ETH 2015-08-07, XLM 2017-01, XRP 2017-05, BCH 2017-08, ADA 2018-09, ATOM 2019-04, LINK 2019-09, DOGE 2019-12, ALGO 2020-01, TRX 2020-03, DOT 2020-08, CRV 2020-09, FIL, UNI 2020-10, AAVE, GRT 2020-12, SOL 2021-06, INJ 2021-08, SHIB 2021-11, AVAX 2021-12, LDO 2022-05, NEAR 2022-06; to 2026-11-17/26 in the stored files. **Days without a bar** (no trade that day): LTC 187, XLM 181, BTC 13, ETH 6, XRP 3, all others 0; no bar with an empty count. Our perpetual's own count: from 2022-03 (13 coins) to 2023-05 (check years only). | C02 (rule: the days missing between the first and last bar; bars with a count of 0 or empty) |
| **History source** | **Kraken spot's downloadable trade-and-candle files** (OHLCVT, free; the count is a column of every candle). Our perpetual: **Kraken Futures analytics** `trade-count` (free, no key). | C (2026-12-18) |
| **Live source** | **Kraken spot's public candles** (`/0/public/OHLC`, its 8th field is the count; free, no key; the last 720 candles of each size). Our perpetual: Kraken Futures analytics, hourly buckets. | C's probe (2026-12-18) |
| **Frequency** | One count per candle: every minute, hour or day, as the bar. | |
| **Refresh time** | Kraken spot's candle of 23:00 to 00:00 had its **count final at 00:00:07**, unchanged after. Futures analytics: the closed hour at once. | C's `trade_count_probe` (2026-12-18; rule: final at the first poll after which it never changes) |
| **Revisions** | The downloadable files against the live candles, same pair and day, 370 days a coin (2024-12-27 to 2025-12-31, 19 coins): **within 1 % on 370 of 370 days on every coin**; equal on 8 coins, on 11 the files hold slightly more (median 0.06 % to 0.1 %). Whether a published live candle changes later: not measured. | C's `trade_count_quality.py` (rule: agree within 1 %) |
| **Stand-in** | Spot's count stands for what spot's crowd does. **For our perpetual's crowd it does not carry** on trade size (a count of each venue's own traders; the rule: no trader earns when two venues' trade sizes differ): the average trade size of spot against the perpetual's, daily, from each perpetual's opening: correlation **0.00 to 0.26, poor on 19 of 19**. The level of activity (the day's count changing) does agree: 0.46 to 0.87, poor on 0 of 19. | C's `trade_count_venue.py` (2026-12-18; rule: poor below 0.3 correlation or 60 % same sign) |
| **Quality** | A second source agrees (the files and the live candles, above). Days without a trade are days without a bar (never a bar of 0). | C02, C |
| **Why it can't leak** | A candle's count is final at its close (7 seconds after it on the live candles); the bot reads a bar's count at the bar's close, never before. The downloadable files and the live candles agree, so the history is what the live bot would have read. | from the refresh time and the revisions above |
