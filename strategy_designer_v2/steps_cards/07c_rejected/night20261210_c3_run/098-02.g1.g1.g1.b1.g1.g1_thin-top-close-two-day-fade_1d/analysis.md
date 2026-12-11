---
line: 7.c no effect
backtest: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d
idea tested: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5897 USD
---
## Findings
- **F1:** The tested situation shows no give-back. In rising calm, a close at 0.9 or more of the range on volume under its 20-day mean is followed by a short-direction unusual 2-day move of +0.27 % (t 0.33, 51 cases). Over 1 day the move is −0.16 % (t −0.34, 99 cases). The top-decile close alone gives +0.53 % (t 0.70, 105 cases) over 2 days and −0.66 % (t −1.52, 185 cases) over 1 day.
- **F2:** The give-back lives just below the very top of the range, not at it. In rising calm, closes at 0.6–0.8 of the range give +1.11 % (t 2.21, 166 cases) and closes at 0.8–0.9 give +1.45 % (t 2.03, 96 cases) over 2 days, against +0.53 % (t 0.70) at 0.9–1.0. A mid-range close at 0.4–0.6 is followed by a rise (−1.33 %, t −2.01, 162 cases).
- **F3:** Volume carries the effect, and it splits by side. Over the 2-day grid in rising calm, lighter volume goes with more give-back (Spearman rho −0.097, p 0.018, 597 cases). The lightest volume quarter gives +0.97 % (t 2.01, 144 cases). The heaviest quarter gives −1.12 % (t −1.97, 164 cases): prices keep rising after heavy days.
- **F4:** On days closing in the upper part of the range (location above 0.6) after a rise, the give-back peaks over 3 days, not 2. Over 3 days the light-volume third gives +1.67 % (t 2.14, 48 cases), the middle third +1.38 % (t 1.54, 56 cases) and the heavy third −0.57 % (t −0.58, 60 cases). Over 2 days the same thirds give +1.03 % (t 1.58), +0.95 % (t 1.62) and −0.26 % (t −0.32).
- **F5:** All upper-close rise days together give +0.57 % (t 1.43, 263 cases) over 2 days, +0.75 % (t 1.43, 164 cases) over 3 days and −2.66 % (t −1.71, 92 cases) over 5 days. The fade is short-lived: by a week the uptrend reasserts.
- **F6:** The effect is uneven across years and coins. Upper-close rise days give +1.79 % (t 2.08) in 2019 and +2.05 % (t 3.45) in 2021, but −0.71 % (t −1.31) in 2016 and −0.31 % (t −0.47) in 2020 over 2 days. BTC, the largest sample, gives −0.24 % (t −0.56, 97 cases), while TRX gives +2.97 % (t 2.03, 12 cases) and BCH gives +2.72 % (t 1.68, 14 cases).
- **F7:** Within upper-close rise days, lightness alone does not grade the give-back monotonically: Spearman rho is 0.044 (p 0.48, 263 cases). The contrast is between light and medium volume on one side and heavy volume on the other.

## Ideas
- `098-02.g1.g1.g1.b1.g1.g1.c1_thin-volume-high-close-fade` (from F3, F4, F2, F5, F7): In a rising, calm market, a day that closes in the upper part of its range after a rise, on volume light against the coin's average volume of the past 20 days, is followed by a fall over the next three days. The fall is larger the lighter the volume against that average.
- `098-02.g1.g1.g1.b1.g1.g1.c2_upper-range-close-two-day-fade` (from F2, F3, F1): In a rising, calm market, a day that closes high in its range but below its very top, after a rise, is followed by a fall over the next two days. The fall is larger the further the day's volume sits below the coin's average volume of the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
