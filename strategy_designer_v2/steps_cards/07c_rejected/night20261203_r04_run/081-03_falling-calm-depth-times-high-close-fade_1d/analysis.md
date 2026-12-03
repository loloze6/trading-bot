---
line: 7.c no effect
backtest: 081-03_falling-calm-depth-times-high-close-fade_1d
idea tested: 081-03_falling-calm-depth-times-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4502 USD
---
## Findings
- **F1:** In the falling calm bars of the explore half (936 bars, 16.7 % of all bars), the next-day unusual move falls steadily as the close moves up the day's range. It is +0.35 % (t 0.78, n 160) for closes in the lowest fifth, -0.44 % (t -1.46, n 203) in the middle fifth, and -0.57 % (t -1.99, n 168) in the top fifth. So the close's nearness to the high does point to a next-day fall, contrary to the test's near-zero reading.
- **F2:** The 60-day decline adds no grading among upper-half closes. The next-day unusual move is -0.41 % (t -0.62) in the deepest third, -0.49 % (t -1.22) in the middle third and -0.35 % (t -1.12) in the shallowest third, 89 cases each. The Spearman correlation of the next-day move with the 60-day return is -0.02. The plan's product of depth and close location, standardised over 61 bars and clipped, therefore weighted the cases on a factor that carries nothing. The supporting check went the wrong way (larger minus smaller half -0.22 %), and the weighted mean came out at -0.02 % (t -0.12).
- **F3:** Among the features read in falling calm, the day's own return grades the next day most strongly (Spearman -0.117), ahead of the close location (-0.072), the 60-day return (-0.023) and the 20-day return (-0.019). Upper-half closes on up days are followed by -0.44 % (t -1.73, n 356). Upper-half closes on down days are followed by -0.24 % (t -0.76, n 113). Lower-half closes are followed by about 0 (+0.04 % on 382 down days, -0.04 % on 71 up days).
- **F4:** The fall after upper-half closes is not even across coins or years. By coin it is LTC -0.82 % (t -3.17, n 210), BTC -0.40 % (t -1.54, n 156), XRP -0.08 % (n 37), XMR +0.53 % (n 59) and ADA +1.51 % (n 11). By year it is 2016 -0.60 % (t -2.71), 2018 -0.82 % (t -2.28), 2019 -0.37 %, 2020 +0.02 % and 2021 +0.62 %, so it is carried by the earlier years.
- **F5:** The falling calm regime itself drifts below the coins' average, about -0.24 % to -0.37 % a day in every 20-day-return third. The test's total move per case was -0.12 % in the short's direction, against a trade cost of 0.32 %. A next-day short pays only if the strong-close fall of about 0.5 % to 0.9 % below drift (F1, F4) holds beyond the regime's own drift.

## Ideas
- `081-03.c1_calm-downtrend-strong-up-close-fade` (from F1, F3, F2, F5): In a falling, calm market, a day that rises and closes near its high is followed by a fall over the next day, and the fall grows with the size of the day's rise times the close's nearness to the day's high.
- `081-03.c2_calm-downtrend-high-close-fade` (from F1, F2, F4): In a falling, calm market, a day that closes in the upper part of its own range is followed by a fall over the next day, and the fall grows with the close's nearness to the day's high, whatever the depth of the past weeks' decline.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
