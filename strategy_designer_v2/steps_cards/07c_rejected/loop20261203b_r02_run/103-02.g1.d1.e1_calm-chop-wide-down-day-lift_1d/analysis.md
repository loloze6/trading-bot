---
line: 7.c no effect
backtest: 103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d
idea tested: 103-02.g1.d1.e1_calm-chop-wide-down-day-lift
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4190 USD
---
## Findings
- **F1:** The tested situation's closing-down condition carries no effect: in choppy calm coin-days, the clustered slope of the unusual move on the day's open-to-close return is near zero at every horizon (h2 -0.14, t -1.03, 223 cases, 142 days; h5 -0.01, t -0.06, 88 cases, 57 days). At 5 days, down days averaged -1.47 % unusual (t -1.26, 52 cases) and up days -0.37 % (t -0.24, 36 cases), which is why the idea's red grading measured -0.00 % (t -0.00, 405 cases).
- **F2:** What does predict the next days is the day's range against its 20-day average range, any direction. Its clustered slope is positive at 1, 2, 3 and 5 days (h1 t 1.71, 451 cases; h2 0.018, t 2.00, 223 cases, 142 days; h3 t 1.61; h5 0.035, t 2.13, 88 cases, 57 days). It fades by 7 days (t -0.12) and 10 days (t 0.64).
- **F3:** The move is graded by width and clearest over 2 days. Unusual 2-day moves by width quarter run -2.38 % (t -2.76), -0.36 %, +0.63 %, +1.44 % (t 1.50), with 56 cases each. Wide days return +1.05 % (strength +0.11, total +1.64 %) against narrow days at -1.32 % (strength -0.16, t -2.27). The top quarter's +2.03 % total move is about 6 times the 0.35 % trade cost.
- **F4:** Narrow, sleepy days drift lower as the brief said. Below-average-range days show unusual moves of -0.54 % over 1 day (t -1.89, 246 cases), -1.32 % over 2 days and -3.94 % over 5 days (t -2.64, 42 cases). Wide days go the opposite way at 5 days: +1.65 % (t 1.67, 46 cases).
- **F5:** The wide-against-narrow split holds on 4 of 5 coins at 2 days. Wide minus narrow unusual move:
- **F6:** The effect is uneven across years. The width ordering at 2 days holds in 2018, 2020 and 2021; in 2021 the narrowest quarter is -3.36 % (t -2.80) and the widest +1.18 %. It fails in 2019, where the widest quarter is -4.56 % (3 cases) and all quarters are negative. At 5 days, 2020 (+3.77 %, t 2.62) and 2021 (-2.57 %, t -2.34) point opposite ways on all choppy calm days, so the edge rests on the width gradient, not on a regime-wide drift.

## Ideas
- `103-02.g1.d1.e1.c1_calm-chop-wide-day-two-day-lift` (from F1, F2, F3, F5): In a choppy, calm market, a day whose high-to-low range is wider than the coin's average daily range of the past 20 days is followed by a rise over the next 2 days, whether it closed above or below its open. The wider the day against that average, the larger the rise.
- `103-02.g1.d1.e1.c2_calm-chop-range-width-five-day-rise` (from F1, F2, F4): In a choppy, calm market, the wider a day's high-to-low range is against the coin's average daily range of the past 20 days, the higher the coin closes over the next 5 days, whatever the day's own direction.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
