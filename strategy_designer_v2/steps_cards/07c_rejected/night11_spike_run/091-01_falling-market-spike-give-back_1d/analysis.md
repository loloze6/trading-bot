---
line: 7.c no effect
backtest: 091-01_falling-market-spike-give-back_1d
idea tested: 091-01_falling-market-spike-give-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3962 USD
---
## Findings
- **F1:** Inside the falling profile, how large an up day is (in usual daily moves) does not grade the 3-day move that follows, which goes against the idea. On the 3-day grid, up days with z above 1.5 had a 3-day unusual move of -0.30 % (long sign, t -0.14, 51 cases), against +0.62 % for z from 0 to 1.5 (t 1.40, 495 cases). The Spearman correlation of z with the 3-day move was -0.03, and the verdict's larger-rise half gave back 0.13 % less than the smaller half.
- **F2:** After a large rise the coin tends to keep rising rather than give the rise back. Falling-profile up days with z above 1 rose a raw +1.97 % from day 1 to day 3 (t 2.27, 99 cases). The fade appears in only one year, with opposite signs across years: 2020 -4.6 % (t -3.48) and 2021 +3.75 % (t 2.02).
- **F3:** The give-back the market did show follows small up days, not large ones. It lands on the next day and shrinks as the rise grows. In coins down more than 10 % over 30 days, the next-day unusual move was -0.97 % after up days with z 0 to 0.5 (t -4.36, 598 cases) and -0.82 % after z 0.5 to 1 (t -2.54, 298 cases). It was -0.03 % after z 1 to 1.5 (t -0.05, 112 cases).
- **F4:** With the 30-day definition the fade of small rises lasts over 3 days. On the 3-day grid, up days with z 0 to 0.5 were followed by -1.12 % (t -2.20, 220 cases), and the size is three times the 0.32 % cost of a trade.
- **F5:** With the 60-day falling profile the next-day fade of small up days also shows, -0.71 % (t -3.46, 743 cases), but it is repaid on days 2 to 3 (+1.10 %, t 2.81, 266 cases). On that definition it is a one-day effect.
- **F6:** The small-up-day fade holds across most coins and years. On next-day moves after z 0 to 1.5 in the falling profile, LTC was -0.70 % (t -2.51), XMR -0.84 % (t -2.29) and BCH -0.52 % (t -1.52); FIL (+1.26 %) was the main exception. By year it was 2018 -0.97 % (t -2.73), 2019 -0.62 % (t -2.40) and 2020 -0.46 % (t -1.77), and near zero in 2021.
- **F7:** What the market did instead after large moves in falling coins was rebound from large down days. This is off the theme. In the falling profile the next-day move grew with the size of the fall: +0.32 % for |z| 0.5 to 1, +0.47 % for 1 to 1.5, +0.76 % for 1.5 to 2, and +2.69 % above 2 (t 2.69, 89 cases).

## Ideas
- `091-01.c1_weak-rise-fades-falling-month` (from F3, F4, F6, F1): In a coin that has fallen over the past 30 days, the smaller a one-day rise is against its usual daily move (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next 3 days.
- `091-01.c2_modest-rise-next-day-fade` (from F5, F3, F6): In a falling market, the smaller a coin's one-day rise in its usual daily moves (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
