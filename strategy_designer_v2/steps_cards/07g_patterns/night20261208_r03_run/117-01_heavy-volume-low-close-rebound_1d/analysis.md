---
line: 7.g patterns
backtest: 117-01_heavy-volume-low-close-rebound_1d
idea tested: 117-01_heavy-volume-low-close-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4271 USD
---
## Findings
- **F1:** The rebound is held almost entirely in the extreme of the low-close × relative-volume product: on down days, the top fifth gives a next-day excess of +1.425 % (t 3.16, 793 cases), while the four lower fifths stay between −0.17 % and +0.13 % (all |t| < 0.6); inside the top fifth, the top twentieth gives +2.50 % (t 2.37, 196) and the next twentieth +1.66 % (t 2.46, 196).
- **F2:** The book trades the flat part of the curve. In the active bars, the lower three forecast fifths earn next-day excesses of +0.35 %, −0.27 % and +0.04 % (|t| < 1.1, about 2,700 cases) while holding 11 % to 37 % of the book. Only the top two fifths earn: +0.74 % (t 2.60, 1,796 cases). This is why the measured size is only +0.17 % per case (t 1.43), under the 0.34 % cost of a trade.
- **F3:** The move lasts beyond one day and grows. On non-overlapping two-day stretches, the top fifth of the product gives a two-day excess of +1.86 % (t 2.32, 403 cases), more than five times the 0.34 % cost; the middle fifths give +0.38 %, +0.12 % and −0.13 % (|t| < 0.3).
- **F4:** Volume carries the effect inside the larger falls. Among down days in the biggest third of falls scaled by the coin's 20-day swing, the top volume fifth gives +1.76 % next day (t 2.88, 494 cases), while the second volume fifth gives −0.80 % (t −1.98, 253 cases). In the smallest third of falls, no volume fifth reaches t 1 (largest +0.48 %, t 0.71).
- **F5:** The top fifth of the product is strongest in a rising, agitated market: +2.54 % next day (t 2.91, 98 cases), against +1.00 % in rising calm (t 1.32), −0.19 % in choppy calm (t −0.18) and +0.82 % in falling agitated (t 1.03). In that regime the book also earned 27.7 bps per bar over 1,407 bars, its best regime with choppy agitated.
- **F6:** Up days show no mirror, as the brief requires. Heavy-volume up days closing near their high give −0.34 % next day (t −0.87, 481), and no up-day cell is positive with t above 0.4.
- **F7:** The effect is spread across coins and periods, not carried by one. In the top fifth of the product, all 10 coins are positive: ETH +1.43 % (t 2.77), XMR +1.52 % (t 2.92), ADA +1.84 % (t 2.50). All four groups of windows are positive too: +1.54 %, +1.01 %, +0.90 % and +1.89 %.

## Ideas
- `117-01.g1_extreme-forced-selling-two-day-rebound` (from F1, F2, F3, F7): On a day the coin closes down, the further the product of its close's nearness to the day's low and its volume against its usual daily level of the past 20 days stands above that product's usual readings over the past two months, the larger the coin's rise over the next two days, with the rise growing faster than the reading at its highest values.
- `117-01.g2_rising-agitated-forced-selling-rebound` (from F5, F1, F6): In a rising, agitated market, on a day the coin closes down, the nearer its close sits to the day's low and the heavier its volume against its usual daily level of the past 20 days, the larger the coin's rise over the next day.
- `117-01.g3_heavy-volume-sharp-fall-rebound` (from F4, F6): On a day the coin falls by a large amount against its own swing of the past 20 days, the heavier its volume against its usual daily level of the past 20 days, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
