---
line: 7.g patterns
backtest: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d
idea tested: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4314 USD
---
## Findings
- **F1:** On all rising calm coin-days, a combined quietness score (light volume and narrow range, each against its prior 20 days) ranks the next moves inversely: Spearman r −0.099 (p 0.001, n 1203) over 1 day and r −0.108 (p 0.009, n 597) over 2 days on the non-overlapping grid.
- **F2:** By quietness quintile, the 2-day unusual move runs from +1.82 % (t by day 2.32) on the loudest fifth through +0.15 %, −0.25 % and −0.54 % to −0.85 % (t −1.50) on the quietest fifth. The 1-day move runs from +1.05 % (t 2.61) to −0.49 % (t −1.81), so most of the gradient comes from the loud end.
- **F3:** Volume alone, with no close-location condition, carries the same gradient. The lightest fifth of days gives −0.70 % over 1 day (t −2.52) and −1.25 % over 2 days (t −2.06). The heaviest fifth gives +0.98 % (t 2.44) and +1.42 % (t 1.94). Rank correlation of the 5-day volume ratio with the next 2 days: r +0.094 (p 0.023).
- **F4:** Close location is not graded at its top, which is why the tested idea's ≥ 0.9 gate added nothing. The 2-day unusual move is −1.68 % (t −2.82) for closes around 0.77 of the range, but only −0.96 % (t −1.55) for closes around 0.93. The tested book's cases moved +0.38 % (t 0.82, 166 days), its total move was 0.3 times the cost of a trade, and its Sharpe was −0.80.
- **F5:** The quietest third of days is followed by a lower 2-day move than the rest on 6 of 8 coins (ETH −1.05 % vs +1.19 %, TRX −3.21 % vs +1.12 %, XRP −0.64 % vs +0.83 %; BTC and BCH go the other way). By year it is lower in 2017 and 2021, about equal in 2019 and 2020, and higher in 2016, so the pattern is spread but uneven.
- **F6:** The quietest fifth's 2-day give-back (−0.85 % unusual) is about three times the 0.29 % cost of a trade, unlike the tested idea's +0.08 % total move. Its own t is under 2, so the size is suggestive, not established.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `098-02.g1.g1.g1.b1.g1.g1.g1_calm-uptrend-quiet-day-fade` (from F1, F2, F3, F5, F6): In a rising, calm market, a quiet day, one whose volume is light against its past 20 days and whose high-low range is narrow against its past 20 days, is followed by a fall over the next two days. The fall is larger the lighter the volume and the narrower the range, the two together.
- `098-02.g1.g1.g1.b1.g1.g1.g2_calm-uptrend-thin-volume-fade` (from F3, F4, F1): In a rising, calm market, the lighter a day's volume against the coin's average volume of the past 20 days, the larger the coin's fall over the next day, whatever the day's close location.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
