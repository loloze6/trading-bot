---
line: 7.b inconclusive
backtest: 137-01.b1_deep-heavy-breakout-more-coins_4h
idea tested: 137-01.b1_deep-heavy-breakout-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4410 USD
---
## Findings
- **F1:** The 12-hour move after a breakout grows steadily with the clearance times the volume ratio. On 3-bar cases split into five equal groups by that product, the unusual move goes -0.36 % (t -2.53, 1085 cases, 689 days), -0.13 %, +0.11 %, +0.20 % and +1.41 % (t 3.16, 597 days); the rank correlation is 0.10. In the depth-by-volume grid, deep and heavy gives +1.48 % (t 3.39, 1103 cases), while shallow and light gives -0.31 % (t -2.02).
- **F2:** Shallow or light breakouts fall back, and they make up most of the cases. The bottom product group loses -0.27 % over the next 4 hours (t -4.42, 1404 cases). The test's mean of +0.13 % (t 1.76) therefore mixes a strong top group with a negative bulk. The test counted every bar where the forecast, standardised against its own last 60 values, rose by 2 points, which is 11847 cases in total.
- **F3:** The top product group holds up under robustness checks:
- **F4:** The plan's horizon is the right one. All breakouts gain +0.245 % over 3 bars (t 1.91), against +0.007 % (t 0.03) over 6 bars and +0.013 % (t 0.05) over 12 bars. The top group's gain over 12 bars falls to +0.75 % (t 1.39).
- **F5:** In the top product group the effect lives in trending markets and is absent in choppy ones:
- **F6:** The deep and heavy cases move more than a trade costs. With the tails clipped, the top group's unusual move (+1.06 %) is about 3.4 times the 0.31 % cost of a trade. The tested book's total move per case (+0.21 %) was only 0.7 times that cost.

## Ideas
- `137-01.b1.b1_deepest-heaviest-breakouts-continue` (from F1, F2, F3, F4, F6): When a 4-hour bar closes above the highest price of the coin's previous 24 hours both far beyond that high, measured against the coin's average 4-hour range over the past 5 days, and on volume far above its bars of the past 5 days, the price rises over the next 12 hours. The rise is larger the more the close clears that high and the heavier the bar's volume, both together.
- `137-01.b1.b2_deep-heavy-breakout-falling-market` (from F5, F1, F3): In a falling market, when a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise is larger the more the close clears that high, measured against the coin's average 4-hour range over the past 5 days, and the heavier the bar's volume against its bars of the past 5 days, both together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
