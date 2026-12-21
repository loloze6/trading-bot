---
line: 7.g patterns
backtest: 140-01.b1.d3_rising-market-heavy-up-momentum_4h
idea tested: 140-01.b1.d3_rising-market-heavy-up-momentum
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5864 USD
---
## Findings
- **F1:** On the 6-bar grid across all regimes, a rising 4-hour bar on light volume (under 0.7 times its prior 30-bar mean) was followed over the next 24 hours by an unusual move of −0.56 % (t −3.14, 2,484 cases on 1,130 days, strength −0.068); this is the largest |t| among the roughly 70 cells I examined.
- **F2:** Among rising bars, the next-day unusual move climbs with the volume ratio, from −0.56 % (ratio under 0.7) and −0.35 % (0.7–1, t −1.25) to +0.65 %, +0.27 %, +0.25 % and +0.78 % (ratio over 3, t 1.18); the effect therefore sits at the light end, and no single heavy bin is significant alone.
- **F3:** Small rising bars, with a bar move of +0.21 to +0.52 of the coin's 30-bar bar-volatility, were followed by −0.61 % (t −2.86, 1,336 cases, 811 days), and +0.05 to +0.21 by −0.39 % (t −2.03); this matches F1, a mild rise with nothing behind it giving back over the next day.
- **F4:** Falling 4-hour bars on heavy volume (ratio ≥ 1.5) in a falling agitated market were followed by +0.74 % (t 2.45, 261 cases, 162 days), but the size is not graded: the slope on volume times fall size has t −0.33, and the heaviest volume quartile of agitated heavy down bars gives −0.72 %; with falling agitated long already held by 7 strategies, this is not a new finding.
- **F5:** Rising calm markets were the weakest place for the 24-hour move, with −0.39 % on all grid bars (t −2.07, 1,093 cases) and −0.51 % after heavy down bars (t −1.71); this is not separable from chance given the number of angles examined.

## Ideas
- `140-01.b1.d3.g1_light-volume-rise-gives-back` (from F1, F2, F3): A rising 4-hour bar traded on volume light against the coin's average 4-hour volume of the past 5 days is followed by a fall over the next 24 hours; the lighter that volume is against the coin's usual, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
