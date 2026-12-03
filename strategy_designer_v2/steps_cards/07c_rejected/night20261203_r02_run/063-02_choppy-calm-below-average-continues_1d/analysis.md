---
line: 7.c no effect
backtest: 063-02_choppy-calm-below-average-continues_1d
idea tested: 063-02_choppy-calm-below-average-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3684 USD
---
## Findings
- **F1:** The tested grading is absent below the average: in choppy calm bars with the close under its 20-day average, the slope of the 10-day excess return on the swing-scaled distance is −0.0129 (t −0.63, 18 non-overlapping cases), at 5 days it is −0.0055 (t −0.45, 34 cases) and at 3 days +0.0022 (t 0.33, 60 cases). The two deepest stretch quintiles (mean distance −3.5 and −1.3 usual moves) fall about equally over 10 days, by −8.0 % and −9.5 % excess, so being further below does not mean a larger fall.
- **F2:** The fall below the average is there as a level, not as a grade: the mean excess return after a close under its 20-day average in choppy calm is −1.95 % over 3 days (t −1.99, 60 cases), −4.8 % over 5 days (t −2.78, 34 cases) and −8.8 % over 10 days (t −3.36, 18 cases). It holds on every coin at 5 days (ADA −8.2 %, BTC −4.6 %, LTC −3.1 %, XMR −7.0 %) and in every year (2016 −0.9 % to 2020 −12.8 %).
- **F3:** Choppy calm is a falling place for these coins as a whole: the mean 10-day excess return over all choppy calm cases is −4.0 % (t −2.19, 41 cases) and −11.9 % over 20 days (t −2.98, 23 cases), negative on all four coins (BTC −3.1 %, LTC −4.6 %, XMR −5.5 %, ADA −15.4 %). Above the average the 10-day excess is only −0.3 %, so the downside is concentrated in weak coins.
- **F4:** What does grade the next fall in choppy calm is the depth below the coin's highest close of the past 20 days, in 20-day swing units. Its slope on the 5-day excess return is +0.0090 (t 2.18, 82 cases; t 1.90 on the 72 cases below a high), and on the 10-day excess return +0.0139 (t 1.82, 41 cases). This is the clearest graded reading of any measure of the situation tried: distance from the 10-, 20- or 50-day average, and the 5-, 10- or 20-day return.
- **F5:** The swing-scaled past return also grades the next fall in choppy calm. By tercile of the 10-day return, the 10-day excess return is −7.2 %, −4.9 % and −0.1 % (14, 13 and 14 cases), and the 5-day excess return is −4.2 %, −2.3 % and +0.3 %. The 20-day swing-scaled return has a slope of t 1.89 at 5 days (82 cases) and t 1.83 at 10 days (41 cases).
- **F6:** The sample is thin: the explore half has only 4 coins (BTC, LTC, XMR, ADA) and 41 non-overlapping 10-day cases in choppy calm. The grades in F4 and F5 have t below 2.2 and must be confirmed on the check half.

## Ideas
- `063-02.c1_choppy-calm-slide-continues` (from F4, F2, F3, F6): In a choppy, calm market, the deeper a coin's close stands below its highest close of the past 20 days, measured in units of its own 20-day standard deviation of daily returns, the larger its fall over the next 5 days.
- `063-02.c2_choppy-calm-weak-drift-continues` (from F5, F3, F1, F6): In a choppy, calm market, the weaker a coin's 20-day return, measured in units of its own 20-day standard deviation of daily returns, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
