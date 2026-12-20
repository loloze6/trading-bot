# The price of leverage (the rate to borrow dollars for crypto trading)

(A data card, `../data_card.md`. Filled 2026-12-20 by session D from measured files; each measure dated, its rule
written before it was measured; the measures: `runs/d1220_data_cards/` (this card's), `runs/night_20261218/data_mechanism/`
(session C, 2026-12-18), `runs/night_20261218/data_sources/` (session D, 2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | What traders pay to borrow dollars for 30 days to trade crypto with leverage: the interest rate of the last loan of the day in a public lending market for margin traders, a share of the loan per day (0.00025 a day is about 9 % a year). | the market's definition (Bitfinex's margin funding market, 30-day dollar loans, `fUSD`, period 30) |
| **Why it could matter** | Borrowed dollars buy coins. When many want to borrow, the rate rises: longs are crowded and leveraged, the ground of a liquidation cascade when the price turns; a cheap rate means little leverage waiting to unwind. | (the reasoning). How it moves with leverage on our venue: its weekly mean against the mean funding of the 19 non-final coins, 2020 on: correlation 0.29 on the levels, 0.30 on the weekly changes (session C, 2026-12-18) |
| **Scope** | One value for the whole market (the same for every coin). | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **From 2016-07-31 to 2026-12-16** (the stored history, 3,779 days); **12 days missing**: 2016-08-03 to 2016-08-11 (9 days, after the lending market's operator was hacked), 2022-10-27, 2025-02-16, 2026-03-25; **31 days at exactly 0** (2016-2017). The choose years 2016-2021 are covered (2016 from August). | L1 (`card_measures.py`, rule: the days missing between the first and last day; the days at exactly 0) |
| **History source** | **Bitfinex's public candles of its lending market** (`api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p30/hist`, free, no key; daily and minute candles from 2016-07-31). | called 2026-12-18 (C) and 2026-12-20 (L2) |
| **Live source** | The same call: the current day's candle is served while the day runs; the closed day's candle is the value. | called 2026-12-20 and 2026-12-21 (below) |
| **Frequency** | Loans trade all day (minute candles exist); **the value is one a day**: the day's last loan (the daily candle's close, UTC days). | the candles |
| **Refresh time** | The day closes at 00:00 UTC; when its candle stops changing and the next day's appears: probed 2026-12-21 around 00:00, see the run record. | `live_probe.py` (rule: "final at" the first poll after which the value never changes again within the probe) |
| **Revisions** | **None found: 0 of 3,779 stored days** differ from a new call (2026-12-20; stored 2026-12-18). | L2 (rule: revised when stored and new differ by more than 1e-12) |
| **Stand-in** | Not used: history and live come from the same source. (The lending market is not our venue: it measures the dollar borrowing of one exchange's margin traders, a market-wide price that lenders can move between venues; how it relates to our venue's funding is above, 0.29 to 0.30.) | |
| **Quality** | **Median rate by year** (a share a day): 2016 0.00040, 2017 0.00071, 2018 0.00019, 2019 0.00032, 2020 0.00035, 2021 0.00020, 2022 0.00025, 2023 0.00047, 2024 to 2026 0.00024 to 0.00025. **Extremes:** 30 days above 5 times their year's median (2018: 13, 2021: 7, 2017: 3, 2019 and 2022: 2, 2016, 2020, 2026: 1; none in 2023 to 2025). **A second source:** none found (no other public dollar lending market with a history from 2016 was reached). | L3 (`card_measures.py`, rule: a day above 5 times the median of its calendar year) |
| **Why it can't leak** | A day's value is its last loan, final when the day ends (00:00 UTC); the bot reads day D's value only after D has ended, never the current day's forming candle. A later call serves the same past values (no revision found). | from the refresh time and the revisions above |
