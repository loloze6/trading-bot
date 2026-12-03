---
line: 7.g patterns
backtest: 096-03_rejection-times-volume-decline_1d
idea tested: 096-03_rejection-times-volume-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4084 USD
---
## Findings
- **F1:** In rising agitated markets the coins show no short-side drift to harvest: on the 3-day grid the drift-adjusted 3-day return averages +0.13 % (t 0.28, 462 cases), and the book lost on every coin but XRP, with mean net trade returns of -1.8 % (BTC, 42 trades), -3.8 % (ETH, 19), -9.6 % (XMR, 20), -5.8 % (ZEC, 9) and +1.1 % (XRP, 8).
- **F2:** New 20-day-high days in this regime are followed by rises, not falls: +2.46 % drift-adjusted over 3 days (66 cases), against -0.26 % on other days (396).
- **F3:** Among new-high days, the rejected ones (lowest third of close location) rise least, +0.13 % (22 cases), and the high-close ones rise most, +4.49 % (22); the rejection removes the rise but brings no fall.
- **F4:** Strength is followed by more strength, the opposite of the short side: the widest-day quintile is followed by +3.96 % (t 3.14, 78 cases), the largest 1-day-return quintile by +3.41 % (t 3.24, 78), the largest 5-day-return quintile by +3.20 % (t 2.54, 78), and closes nearest the 20-day high (top quartile) by +2.29 % (day-clustered t 2.28, 98).
- **F5:** The book's losses gather where the regime rally carried on: in w4, w5 and w6 the summed daily book returns are -14.5, -5.6 and -7.3 points, and the drift-adjusted returns of all cases in those windows are +0.4 %, +2.5 % and +2.0 %; neither the largest entry forecasts (mean -13.6, -4.3 % per trade) nor the smallest (-2.3, -4.8 %) avoid losses.
- **F6:** The one short-side pattern, Thursdays, -1.62 % over 3 days (66 cases, about t -2.2), is a single weekday among seven, with no grading and no mechanism, so it does not stand out from the many angles looked at. The other angles also showed nothing on the short side: stretch over the 50-day and 200-day means, age of the regime period, days since the last new high, 20-day return, down-day volume and lower shadow. Each had |t| < 2 in the falling direction.

## Ideas
- No ideas: In rising agitated markets every pattern that stands out (new highs, wide days, big up days, closes near the high) is followed by continuation upward (F2, F4), which is the long side the regime map already holds six times. The rejected new-high situation removes the rise without producing a fall (F3), and the only short-side reading, Thursdays (F6), is not distinguishable from chance across the angles examined, so no short idea in this regime is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
