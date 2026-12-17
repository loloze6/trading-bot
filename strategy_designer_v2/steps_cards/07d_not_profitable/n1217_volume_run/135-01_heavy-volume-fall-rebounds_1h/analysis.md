---
line: 7.d confirmed, not profitable
backtest: 135-01_heavy-volume-fall-rebounds_1h
idea tested: 135-01_heavy-volume-fall-rebounds
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4676 USD
---
## Findings
- **F1:** The idea's effect sits only in its strongest cases. On the 48-hour grid, the top fifth of forecast-positive cases has an unusual move of +1.63 % (strength 0.16, t 2.43, 406 cases on 224 days). The four lower fifths lie between −0.57 % and +0.47 % (t between −1.15 and +0.38). All forecast-positive cases together earn only +0.22 % (t 0.56, 2031 cases), so the book's many small-forecast positions carry no rebound.
- **F2:** The book fails against holding because it trades almost every small fall at a small size. The forecast is positive on 2031 of 4068 grid cases and the book is in a position on 93 % of days, with a mean allocation of 0.20 to 0.60 by forecast fifth. Its mean daily return is below holding's in 8 of the 10 regime groups (for example rising agitated +0.21 % against +0.59 %). Trades entered on the lowest forecasts earn more gross (+2.32 % over 135 hours) than those on the highest (+0.78 % over 82 hours), which is the coin's drift earned by long holds, not the rebound.
- **F3:** Per forecast band at 48 hours, the move follows the forecast and clears the cost only at the top:
- **F4:** The grading holds on both of the idea's parts. The largest falls on the heaviest volume (top third of fall size and top third of volume multiple) rebound +1.37 % over 48 hours (t 1.73, 273 cases). The smallest falls on the lightest volume keep falling, −1.38 % (t −2.07, 240 cases).
- **F5:** The rebound lives where the coin has been falling and agitated, and the regime alone does not explain it:
- **F6:** The Calmar failure comes from long low-conviction exposure through a bear market. The deepest fall is −51 % over 259 days (w11 to w13), with the book's daily returns summing to −60 % against holding's −84 %. The book held 0.29 to 0.55 of its value through these days, losing most on choppy and rising days (choppy agitated −0.96 % a day, rising calm −0.75 %). In 2018 its forecast-positive cases lost −1.31 % (t −1.56).

## Ideas
- `135-01.d1_largest-heavy-falls-rebound` (from F1, F2, F3, F4, F6): A 24-hour fall rebounds over the next two days, and the rebound grows faster than in proportion to the fall's size against the coin's usual daily swing over the past 30 days times its 24-hour volume against the coin's average day over the past 30 days. Small, light falls see no rebound, and the largest falls on the heaviest volume carry it.
- `135-01.d2_heavy-falls-rebound-in-declines` (from F5, F1, F6): In a falling, agitated market, a 24-hour fall rebounds over the next two days, and the rebound is larger the bigger the fall is against the coin's usual daily swing over the past 30 days and the heavier its 24-hour volume is against the coin's average day over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
