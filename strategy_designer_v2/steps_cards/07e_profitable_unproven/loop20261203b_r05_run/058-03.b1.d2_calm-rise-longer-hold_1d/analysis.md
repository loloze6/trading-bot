---
line: 7.e profitable but not proven
backtest: 058-03.b1.d2_calm-rise-longer-hold_1d
idea tested: 058-03.b1.d2_calm-rise-longer-hold
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5449 USD
---
## Findings
- **F1:** Half of the book's gain is the coins' own rise. In the rising calm regime the book earns 45.8 bps a day; 22.1 bps of that is the market's own rise (position × the coin's mean daily return) and 23.6 bps is timing.
- **F2:** The gain is concentrated in one year and one coin. 2020 carries 2.99 of the book's 4.38 summed in-regime daily return (68 %, 496 days), windows w14 and w15 carry 3.38 of 4.38, and BTC carries 1.97 of 4.38 (45 %).
- **F3:** The tested grading above the average is not shown. When only cases where the close is above its 20-day average are kept, the slope of the excess return on the distance has a date-clustered t of only 1.15, 1.08 and 0.99 at 5, 10 and 15 days (106, 50 and 35 cases). Without 2020 the full slope falls to t 0.87 at 5 days and 0.55 at 10 days.
- **F4:** What does separate the cases is whether the close is above or below its 20-day average.
- **F5:** The signal that comes closest to significance at a shorter horizon repeats an idea already held.
- **F6:** In-regime coin returns barely beat the coin's normal drift, so the regime itself adds little over plain holding.
- **F7:** Trades are long and their profit is moderately concentrated. There are 193 trades lasting 23.3 days on average, 62 % of them win, and the top 10 trades make 1426 of the 3612 summed net percent (39 %).

## Ideas
- `058-03.b1.d2.e1_calm-rise-signed-average-distance` (from F4, F3, F1): In a rising, calm market, the higher a coin's close stands against its 20-day average, from well below it to well above it, the more the coin rises over the next 15 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
