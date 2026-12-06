---
line: 7.g patterns
backtest: 097-02_large-rise-strong-close-fade_1d
idea tested: 097-02_large-rise-strong-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4568 USD
---
## Findings
- **F1:** In choppy calm coin-days, up days closing in the top quarter of their range were followed by a short-side unusual 2-day move of +2.78 % (t_day 3.31, 66 cases on 52 days). Other choppy calm days showed +0.20 % (t_day 0.39, 178 cases), a Welch t of 2.94 for the difference. The brief's situation does carry a fade beyond the regime's drift.
- **F2:** Among choppy calm up days, the fade grows with how high the close sits in the day's range. By close-location tercile the 2-day short-side unusual move was 0.94 % (t 1.16), 1.17 % (t 1.54) and 3.25 % (t 3.00, 43 cases on 35 days), lowest to highest.
- **F3:** The upper shadow, as a share of the day's range, grades the fade the other way. By tercile the move was 3.36 % (t 3.09), 1.24 % (t 1.62) and 0.76 % (t 0.95), smallest to largest shadow, with a Spearman rho of -0.22 (p 0.012) against the 2-day move. Days given back within the day fade least, as the brief claims.
- **F4:** The rise's size against the 30-day mean range, the tested idea's grader, does not grade the fade inside the situation. Its terciles gave 2.87 %, 3.98 % and 2.82 %. The product of close location and rise size graded only weakly (top tercile 2.68 % t 2.42; Spearman rho 0.19, p 0.045). This explains why 097-02, sized by the rise, failed its grading check and found no unusual move (-0.17 %, t -0.46).
- **F5:** The fade after the situation continues past 2 days. Counting all situation bars (overlapping, information only, 138 cases on 108 days), the short-side unusual move was 1.18 % at 1 day (t 2.37), 1.63 % at 2 days (t 2.56) and 2.47 % at 3 days (t 3.50).
- **F6:** The fade points the same way across coins and years. By coin, on grid cases, it was BTC 3.13 %, LTC 2.63 % (t 2.42) and XMR 2.11 %. By year it was positive in all five years with cases: 2016 2.18 %, 2018 2.31 %, 2019 0.96 %, 2020 5.18 % and 2021 2.61 %. This rests on only 4 coins in the explore half. The 2-day fade of about 2.8 % is about 8 times the 0.34 % cost of a trade.

## Ideas
- `097-02.g1_choppy-calm-high-close-fade` (from F1, F2, F4, F6): In a choppy, calm market, an up day is followed by a fall over the next 2 days that is larger the higher the day's close sits in its high-low range, so that a close at the high fades most.
- `097-02.g2_small-upper-shadow-fade` (from F3, F5, F1): In a choppy, calm market, an up day is followed by a fall over the next 3 days that is larger the smaller the day's upper shadow is as a share of its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
