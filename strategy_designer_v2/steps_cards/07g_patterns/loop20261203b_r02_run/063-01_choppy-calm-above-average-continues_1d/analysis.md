---
line: 7.g patterns
backtest: 063-01_choppy-calm-above-average-continues_1d
idea tested: 063-01_choppy-calm-above-average-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4026 USD
---
## Findings
- **F1:** In choppy calm bars, the day's high-low range divided by the coin's 20-day standard deviation of daily returns predicts the next 5 days' excess return. Spearman rho is 0.334 (88 non-overlapping cases on 57 days, slope t 2.88 with the cases of one day summed). By quartile of range, the mean 5-day excess returns are -3.69 %, -3.76 %, +1.14 % and +2.24 %, and the top quartile beats the bottom with Welch t 2.77.
- **F2:** The same range-to-forward-return link is positive at every horizon tested in choppy calm. Day-summed t is 1.74 at 1 day (rho 0.137, 443 cases), 2.23 at 2 days (rho 0.227, 223 cases), 1.82 at 3 days, 2.88 at 5 days and 1.25 at 10 days (rho 0.279, only 46 cases). The 1-day excess return rises steadily by quartile: -0.89 %, -0.51 %, +0.28 %, +0.55 %.
- **F3:** The link is strongest in choppy calm. At 5 days the day-summed t is 2.88 there, against -0.32 in choppy agitated, 1.14 in rising calm, 1.96 in falling calm, -0.60 in rising agitated and 0.83 in falling agitated. At 2 days it is 2.23 in choppy calm and 1.56 or lower in every other regime.
- **F4:** Within choppy calm, the 5-day link is positive on every coin and in three of four years. By coin, rho is 0.426 for BCH, 0.251 for ETH, 0.389 for XMR, 0.204 for XRP and 0.119 for ZEC. By year, rho is 0.418 in 2019, 0.231 in 2020 and 0.232 in 2021; 2018 is -0.400 on only 4 cases. The range alone, not scaled by the swing, gives t 2.45 at 5 days, so the effect is not an artefact of the scaling.
- **F5:** The wide-range effect does not depend on the day's direction. In the top range quartile at 5 days, down days average +1.11 % and up days +4.66 %. In the bottom quartile, down days average -5.52 % and up days -1.06 %. A wide day of either sign is followed by a rise and a narrow day by a fall, which is not a continuation of the day's own move.
- **F6:** The tested stretch shows no reliable grading in these windows. For distance above the 20-day average in swing units, rho is 0.041 at 5 days (p 0.71) and 0.137 at 10 days (p 0.36, 46 cases). The mean 10-day excess return over all in-regime grid cases is -2.72 % (t -1.49, 55 cases). This matches step 5's "no effect" (t 0.79) and an unusual move of +0.84 % with t 0.64.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `063-01.g1_calm-chop-wide-day-rises` (from F1, F2, F3, F4, F5): In a choppy, calm market, the wider a coin's daily high-low range is against its own 20-day standard deviation of daily returns, the larger its rise over the next 5 days, whichever way that day closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
