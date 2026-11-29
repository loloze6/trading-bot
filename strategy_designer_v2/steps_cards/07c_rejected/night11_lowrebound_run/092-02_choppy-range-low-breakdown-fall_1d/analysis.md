---
line: 7.c no effect
backtest: 092-02_choppy-range-low-breakdown-fall_1d
idea tested: 092-02_choppy-range-low-breakdown-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 3.9676 USD
---
## Findings
- **F1:** Where the book held a short (forecast below 0, 5-day grid, explore half), the coin rose instead of falling: 216 cases on 119 days, mean excess 5-day return +0.59 % (day-grouped t 0.27) and mean raw 5-day return +2.27 %. The verdict reads the same over all windows: unusual move +0.38 % against the short, t 0.98, over 800 days.
- **F2:** In the choppy profile, closes truly at the 30-day closing low are rare. Only 8 of 123 five-day grid cases are within 0.5 % of the low, and 3 more are within 0.5–2 %. The forecast's split into thirds by its own size separated almost nothing (largest third minus smallest third −0.12 %). So the book measured a forecast whose size tracks closeness only weakly, not the closeness the idea names.
- **F3:** Measured on the raw distance to the 30-day low, the idea's grading appears at longer horizons in the choppy profile. The Spearman correlation of distance with excess return is +0.23 at 5 days and +0.31 at 10 days, against −0.01 at 1 day and +0.04 at 3 days. Closes within 0.5 % of the low then fell an excess −16.5 % over 5 days (t −2.98, 8 cases). The far end (>20 % above the low) rose +13.7 % (t 1.23, 35 cases), carried by outliers such as DOGE's far third (+55.9 %).
- **F4:** In the choppy profile, near-low closes fell more after deeper 30-day falls, the opposite of the brief's "flat month falls" (nearest third of distances, 5 days):
- **F5:** The nearest third of distances had a negative 5-day excess return in every year 2018–2021 (−14.5 %, −3.57 %, −1.07 %, −4.61 %). The farthest third was positive in 2018, 2020 and 2021 (+4.87 %, +2.49 %, +11.35 %). The ordering holds across years, but every year's t is below 1.4.
- **F6:** Outside the choppy profile the breakdown does not appear. In the falling profile, closes within 0.5 % of the 30-day low returned +0.98 % excess over 5 days (t 0.29, 57 cases). Closes within 2 % returned +2.55 % over 10 days (t 0.78, 37 cases), so a falling market shows a slight rebound, not a fall.

## Ideas
- `092-02.c1_choppy-range-low-ten-day-fall` (from F3, F5, F2): In a choppy market, the nearer a close is to the coin's lowest close of the past 30 days, the larger its fall over the next 10 days.
- `092-02.c2_choppy-deep-slide-low-continues` (from F4, F6): In a choppy market, when a coin closes near its lowest close of the past 30 days, the deeper its 30-day fall into that low, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
