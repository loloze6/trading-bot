---
line: 7.b inconclusive
backtest: 092-01_flat-month-low-breakdown-fall_1d
idea tested: 092-01_flat-month-low-breakdown-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3952 USD
---
## Findings
- **F1:** The tested book never graded its bet: inside the regime the forecast was -3.33 on all 1,334 recorded bars. The two 30-day-return components were clipped to 0..10 and then capped at 0, so they were always 0. Step 5 therefore measured every close near the monthly low alike (unusual move +0.50 %, t 1.04, 663 days), and its supporting check could not be computed (None).
- **F2:** Graded as the idea states it, by the size of the 30-day return against the coin's usual 30-day move, the effect is clear. On non-overlapping 5-day cases at the monthly low, the flattest quartile's unusual short move is +5.2 % (t 2.43, 48 cases, strength 0.27) and the deepest quartile's is -4.5 % (t -0.91, strength -0.30), falling steadily through q2 (+0.9 %) and q3 (-0.3 %). The Spearman correlation between the month's size and the 5-day unusual move is -0.21 (p 0.003).
- **F3:** The effect is clearer over 10 days than over the plan's 5. The flattest quartile's unusual short move is +8.7 % (t 3.64, 46 cases), against -6.3 % for the deepest quartile. The flatter half is +4.75 % (t 2.09, 90 cases on 52 days) and the deeper half -3.98 % (t -1.06); Spearman rho is -0.22 (p 0.003).
- **F4:** The flatter-half effect over 10 days is on the idea's side in every year: 2018 +7.1 %, 2019 +4.3 %, 2020 +3.8 %, 2021 +4.5 %. It holds in both parts of the explore half (w1-w14 +5.9 %, t 2.02; w15-w18 +3.5 %, t 1.01) and in 5 of the 7 coins with three or more cases (ADA +7.4 %, DOGE +10.9 %, ZEC +5.2 %, BCH +7.0 %, TRX +5.1 %; ATOM -1.8 % and CRV -12.6 % against).
- **F5:** Standardising the 30-day return on its own last 60 days, as the plan's config tried, shows no gradient over 10 days: the flattest quartile is -3.9 % and the deepest +3.4 %, both with t under 1. The idea's grading only appears against the coin's usual 30-day move.
- **F6:** The fall after flat months is a fall relative to the coins' drift, not an outright fall. Over 10 days the flatter half's total short move is 0.00 % and the deeper half's -4.8 %, while the drift in the short direction is about -0.56 % per 5 days. Light-volume lows lean the brief's way (5-day unusual short move +2.5 %, t 1.58) and heavy-volume lows the other way (-3.2 %, t -0.86).

## Ideas
- `092-01.b1_flat-month-low-usual-move-graded` (from F1, F2, F4, F5): When a coin closes near its lowest close of the past 30 days, the closer its 30-day return is to zero, set against the coin's usual 30-day move, the larger its fall over the next 5 days.
- `092-01.b2_flat-month-low-ten-day-fall` (from F2, F3, F4, F5, F6): When a coin closes near its lowest close of the past 30 days, the closer its 30-day return is to zero, set against the coin's usual 30-day move, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
