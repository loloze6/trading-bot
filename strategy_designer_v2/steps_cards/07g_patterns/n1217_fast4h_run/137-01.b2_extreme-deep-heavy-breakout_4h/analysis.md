---
line: 7.g patterns
backtest: 137-01.b2_extreme-deep-heavy-breakout_4h
idea tested: 137-01.b2_extreme-deep-heavy-breakout
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4621 USD
---
## Findings
- **F1:** The tested effect sits only in the deepest and heaviest breakouts. On 3-bar grid breakouts split into quintiles of clearance × volume, the excess 12-hour return rises from -30 bps (t -1.75, n 519) through -13, -9 and +33 bps to +185 bps (t 2.75, n 519) in the top quintile. In the 3 × 3 split, only high clearance with high volume stands out: +189 bps (t 2.93, n 539), against -40 bps (t -2.47, n 475) for shallow and light breakouts. The book already holds 518 of the 519 top-quintile cases.
- **F2:** The deep, heavy breakout's gain is a 12-hour effect that fades. Its top quintile earns +185 bps over 12 hours (t 2.75), +61 bps over 24 hours (t 0.86, n 234) and +57 bps over 48 hours (t 0.45, n 122). It does not hold in every place: ZEC +6 bps (t 0.09), ATOM -59 bps, GRT -343 bps, and the windows w11, w8 and w18 are negative.
- **F3:** The effect lives in rising trends and is absent in choppy ones. High-clearance breakouts earn over 12 hours:
- **F4:** In a rising calm market, a close below the prior 24-hour low keeps falling, and more so the deeper and heavier it is. Over 12 hours, all such breakdowns give -65 bps (t -2.78, n 181). By tercile of depth × volume, the top tercile gives:
- **F5:** Friday's first bar is followed by a 24-hour rise, but the effect has faded and is not new. Its excess is +56 bps (t 3.76, n 1760), carried by the 00:00 bar (+54 bps, t 3.29, n 1557). By year it is +149 bps in 2019 (t 6.09), +67 in 2020 (t 3.02) and -11 in 2021 (t -0.32). The map already holds a late-week gain (045-01), so I write no idea from it.
- **F6:** Two other patterns stand out but give no idea. On every bar, the top decile of bar return measured in mean ranges continues by +41 bps over 12 hours (t 2.27, n 2378), then fades over 24 hours (t 0.60). The calmest volatility tercile drifts slightly lower over 12 hours (-8.8 bps, t -2.62, n 7926).

## Ideas
- `137-01.b2.g1_rising-market-deep-heavy-breakout` (from F1, F2, F3): In a rising market, when a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise grows with the bar's clearance of that high (against its average 4-hour range over the past 5 days) times its volume (against its bars of the past 5 days).

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `137-01.b2.g2_calm-uptrend-heavy-low-break` (from F4): In a rising, calm market, when a 4-hour bar closes below the lowest price of the coin's previous 24 hours, the price falls further over the next 24 hours. The fall grows with the bar's distance below that low (against its average 4-hour range over the past 5 days) times its volume (against its bars of the past 5 days).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
