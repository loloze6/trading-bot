---
line: 7.g patterns
backtest: 114-02_young-fall-bounce-given-back_1d
idea tested: 114-02_young-fall-bounce-given-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4285 USD
---
## Findings
- **F1:** In the falling regime, a quiet 5 days predicts a fall over the next 10. On the non-overlapping 10-day grid, the quietest quarter of cases by the absolute 5-day return scaled by 30-day volatility had a 10-day excess return of -6.21 % (t by day -2.41, 35 cases, 37 % up). The other three quarters had +0.04 %, +3.12 % and +0.84 %, and the Spearman correlation of that absolute scaled move with the 10-day excess is +0.24.
- **F2:** The quiet-week fall in the falling regime is negative in every year of the explore half: -12.8 % in 2018 (t -4.6, 6 cases), -5.6 % in 2019 (t -2.1, 12), -1.5 % in 2020 (10) and -8.3 % in 2021 (7). It is strongest in falling calm, at -7.87 % (t -3.17, 16 cases, 25 % up).
- **F3:** Round 1 points the same way with a different cut. In the falling regime, the middle quintile of raw 5-day returns (-1.5 % to +1.4 %) had a 10-day excess of -7.26 % (t -3.43, 32 cases, 41 % up), while both extreme quintiles were positive (+5.36 % and +2.32 %).
- **F4:** The quiet-week effect shows only at 10 days. Over a 5-day horizon the quietest quarter in the falling regime is flat, at -0.12 % (t -0.10, 70 cases), and the Spearman correlation is -0.001.
- **F5:** The brief's age effect does not appear, and if anything it points the other way. In the falling regime, 10-day excess returns by days in the state were +0.65 % for 0 to 20 days (77 cases), +1.60 % for 20 to 40 (35), -3.24 % for 40 to 80 (t -1.5, 45) and -2.58 % for 80 to 160 (17). The Spearman correlation of age with excess is -0.11, so young declines did not fall more.
- **F6:** The tested book lost money. Its 323 short trades lost a mean of -7.29 % after fees (median -4.54 %). They lost more the weaker the entry forecast: -11.2 % (t -4.2) in the weakest quarter and -5.6 % (t -5.5) in the strongest half.
- **F7:** Most of the loss came in falling agitated, where shorting rebounds fights the rise. There the book averaged -38 bps a day while the coins rose +61 bps a day; in falling calm it was -16 bps against the coins' +16 bps. Falling agitated as a whole had a 10-day excess of +3.36 % (50 cases), a rebound the regime map already holds with 5 long strategies.

## Ideas
- `114-02.g1_quiet-pause-in-decline-resumes` (from F1, F2, F3, F4): In a falling market, the smaller the coin's move over the past 5 days compared with its usual daily swing over the past 30 days, the larger its fall over the next 10 days. A quiet pause inside a decline is followed by the next leg down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
