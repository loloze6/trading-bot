# Which side traders hold (accounts long against short; the largest traders')

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c09_positioning.py` (this card's), session D's `bitfinex_positions.py` (2026-12-18).
The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | Among the accounts holding a position on a coin's perpetual, the share holding it long (the rest short), counted in accounts, not in size; the same share among the largest 20 % of accounts (by position). | the exchange's own count (Kraken Futures analytics `long-short-info`: long and short account counts; `top-traders`: the same for the top 20 %) |
| **Why it could matter** | When most accounts lean one way, the crowd is one-sided: a contrarian sign; when the largest traders lean against the crowd, the informed may be on the other side. | (the reasoning; no measure) |
| **Scope** | One value per coin and per day. | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | S1 (2026-12-21) |
| **Time coverage** | All accounts **from 2023-05-31**, the top 20 % **from 2024-01-09**, to today (the current day forming), **0 days missing** on every coin. **None in the choose years 2016-2021.** | S1 (rule: the days missing between the first and last day) |
| **History source** | **Kraken Futures analytics** (`long-short-info`, `top-traders`; free, no key; daily and hourly buckets). | read 2026-12-21 |
| **Live source** | The same analytics (the current bucket forming until it closes). | |
| **Frequency** | Hourly or daily buckets. | |
| **Refresh time** | A closed bucket at once after it ends (as the venue's other analytics; not probed for this one). | not measured for this series |
| **Revisions** | **Not measured** (no stored copy to compare with). | |
| **Stand-in** | **Does not carry** (each venue's crowd holds its own side; no trader earns when two venues' crowds lean differently). Measured: Bitfinex's margin longs and shorts (by size, from 2016-11 on BTC, ETH, LTC) against Kraken's long share, 2023-05 to 2026-12, 12 coins: daily changes correlated **-0.08 to 0.09, poor on 12 of 12**. Binance's long/short ratio (from 2021-12): not measured (Binance's API refused here, 451; its archive answers). | `bitfinex_positions.py` (2026-12-18; rule: poor below 0.3 correlation or 60 % same sign) |
| **Quality** | **Thin on most coins:** the median number of accounts behind a day's share, 2023-05 to 2026-12: BTC 2,645, ETH 1,267, XRP 695, DOGE 431, ADA 373 … GRT 58, LDO 72 (days with fewer than 100 accounts: GRT 1,266 of 1,301, LDO 1,118, BCH 601, ALGO 598); **the top 20 %**: BTC 576, ETH 272, XRP 148, the 16 others 12 to 90 accounts (fewer than 100 on every day for 12 coins). A share of a few dozen accounts moves with one or two traders. | S2 (rule: the median daily count of accounts; a day with fewer than 100 noted as thin) |
| **Why it can't leak** | A closed day's counts are final when the day closes; the bot reads closed days only, never the forming one. Revisions not measured: until they are, a past day read today may differ from what was known then. | from the refresh time above |
