---
line: 7.e profitable but not proven
backtest: 133-03.e1_up-volume-shift-ten-day-rise_1d
idea tested: 133-03.e1_up-volume-shift-ten-day-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4435 USD
---
## Findings
- **F1:** The book's gain is part market rise and part timing: on 801 rising-calm days it earned 46.1 bps a day (t 4.49), of which 19.2 bps is the market's own rise (position × coin mean) and 26.9 bps is timing (t 2.64).
- **F2:** The book's sum rests on two coins and three windows: BTC carries 1.956 and ETH 2.053 of a total near 5.16, while ATOM (−0.025), DOGE (−0.108) and BCH (0.033) earn almost nothing. Windows w11, w14 and w15 carry 3.40 of the sum, w18/2021 lost (−0.278 / −0.010), and the top 10 days are 40 % of the summed daily gain.
- **F3:** Once the coin's own recent path is known, the volume lean adds nothing. On the in-regime 10-day grid, the up-day volume share's slope falls from t 1.83 alone to t 0.27 with the coin's swing-scaled 10- and 30-day returns beside it (92 cases). The plan's change form falls from t 1.08 to t 0.30; at 5 days, share10 goes from t 1.85 to t −0.08 (190 cases).
- **F4:** The forecast is largely a disguised recent-rise measure. Its Spearman correlation is 0.57 with the swing-scaled 10-day return and 0.72 with the 10-day up-volume share, and those two correlate at 0.79. Alone, the swing-scaled 10-day return predicts the 5-day excess return better than any volume measure (Spearman 0.166, p 0.022, t 2.38, 190 cases).
- **F5:** The excess move sits only in the top quartile of either measure, at 10 days. In the top quartile of the swing-scaled 10-day return it is +10.25 % against −2.1 % to +0.9 % in the other three (23 cases each). In the top quartile of up-volume share it is +9.53 % against −1.5 % to +1.3 % (27 cases each). This is the same cases seen twice (F4).
- **F6:** Neither horizon nor a better entry carries the gain. The forecast's in-regime rank correlation with excess return rises from 0.053 at 1 day to 0.157 at 10 days and 0.106 at 20 days, never with p below 0.05. Next-day coin returns on days in a position (55.5 bps, 919 days) do not differ from flat in-regime days (34.8 bps, 345 days; Welch t 0.66).
- **F7:** The gain is carried by the largest positions. Positions above 1 had next-day coin returns of 125.5 bps and summed 3.43 of the book. Positions between 0.5 and 1 had 69.0 bps and summed 1.81. Positions under 0.5 had 3.4 bps and summed −0.07. Size here follows the forecast scaled by the volatility-target sizing, so it is the strongest recent calm rises (F4, F5) that pay.

## Ideas
- No ideas: The book earns from swing-scaled continuation of a calm rise, already listed several times in the rising calm long cell (107-01.e2.e1, 058-03.e1, 107-03.e1.e1.e1). The brief's volume lean adds nothing once that price path is known (F3), which is the brief's own stated condition for the theory being wrong, so neither an on-theme repair nor a new discovery is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
