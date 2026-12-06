---
line: 7.g patterns
backtest: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks_1d
idea tested: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3876 USD
---
## Findings
- **F1:** The tested idea's book lost on its short side in rising agitated markets: on regime days with a short position, the next-day gain averaged -0.42 % (t -3.29, 492 coin-days), while long positions earned +0.13 % (t 1.68, 682 coin-days). Shorting a coin by its volume growth in this market fought the coin's own rise.
- **F2:** Across the rising agitated grid, the coins' mean return above their normal drift could not be told from 0 at any horizon: +0.18 % over 5 days (t 0.22, 274 cases on 161 days), +1.10 % over 10 days (t 0.59, 135 cases on 80 days) and +0.25 % over 20 days (t 0.06, 62 cases on 38 days).
- **F3:** Of the 30 situation measures tested against the excess return that followed (10 measures over 5, 10 and 20 days), the strongest were small and pointed to continuation, which is the long side. The 5-day return gave rho +0.143 (p 0.02, 264 cases), with the top third at +1.65 % and the bottom third at -2.46 % (t 2.03). Nearness to the 20-day high gave rho +0.132 (p 0.045) over 5 days and +0.149 (p 0.11) over 10 days. With 30 tests, neither stands out from chance.
- **F4:** The angles that could favour a short pointed the other way or were noise. Recent 5-day volume against the 60-day mean gave rho -0.07 to -0.29 (p ≥ 0.15). Today's largest standardised rise was followed by a further +0.80 % the next day (t 2.11, 237 coin-days), not a fall, and no z-quintile of the day's move had a negative next-day mean.
- **F5:** The patterns that did reach |t| > 2 do not hold across coins or are one of many looks. The Sunday next-day return was +1.30 % (t 2.35, 198 days), one of 7 weekdays. The 10-day correlation of nearness to the high was +0.40 on XMR and -0.14 on ETH, with +0.01 on BTC, which holds 642 of the 1,408 regime coin-days.

## Ideas
- No ideas: In rising agitated markets, no situation measured (returns over 5 to 60 days, distance from the high, the day's range and close, recent volume, volatility, weekday, the size of the day's move) was followed by a fall large enough to stand out from chance after about 40 looks. The few patterns near significance point to continuation, the long side outside this research's short box, so no short idea is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
