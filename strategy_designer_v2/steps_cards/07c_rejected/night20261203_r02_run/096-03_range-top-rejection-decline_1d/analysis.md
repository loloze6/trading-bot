---
line: 7.c no effect
backtest: 096-03_range-top-rejection-decline_1d
idea tested: 096-03_range-top-rejection-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3855 USD
---
## Findings
- **F1:** On the tested situation the coin rose instead of falling. On choppy calm days whose high reached the 30-day high and closed back below it, the move over the drift was +0.84 % over 3 days (t 0.52, 13 grid cases) and +0.61 % over 1 day (t 1.14, 34 cases), against the step 5 verdict's short-direction -1.53 % (t -1.58, 96 case-days).
- **F2:** Choppy calm days as a whole were followed by declines, and the decline grew with the horizon. The move below the drift was -1.14 % over 3 days (t -2.08, 164 cases), -2.46 % over 5 days (t -2.69, 97) and -4.87 % over 10 days (t -2.98, 48). The decline in this regime happens on the days that do not touch the range top, not on the push days.
- **F3:** At the plan's 3-day horizon the upper shadow did not grade the fall; the correlations point slightly the wrong way:
- **F4:** Over 10 days the long shadow does carry a fall:
- **F5:** The choppy calm decline was larger after a falling week than after a rising one. Days whose 5-day return was 0 or below were followed by a 3.64 % short-direction move over 5 days (t 2.13, 29 cases), against 1.06 % (t 0.87, 43) after a rise. Over 10 days the lowest 5-day-return tercile gave +11.96 %, against +0.5 % and +1.4 % for the other two.
- **F6:** The short-direction 3-day move on choppy calm days was positive on 3 of 4 coins: ADA +1.65 %, BTC +1.33 %, XMR +0.94 %, LTC 0.00 %. It was also positive in 2016, 2018, 2019, 2020 and 2021. The regime's decline is broad, not one coin or one year, but it rests on 119 grid cases.

## Ideas
- `096-03.c1_upper-shadow-ten-day-decline` (from F4, F2, F3): In a choppy, calm market, the longer a day's upper shadow is against the coin's average daily range over the past 30 days, the larger the coin's fall over the next 10 days.
- `096-03.c2_rejected-push-share-decline` (from F4, F2): In a choppy, calm market, the larger the share of a day's range taken by its upper shadow, the larger the coin's fall over the next 10 days.
- `096-03.c3_failed-bounce-after-weak-week` (from F5, F2, F1): In a choppy, calm market, on a day with an upper shadow, the lower the coin's 5-day return, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
