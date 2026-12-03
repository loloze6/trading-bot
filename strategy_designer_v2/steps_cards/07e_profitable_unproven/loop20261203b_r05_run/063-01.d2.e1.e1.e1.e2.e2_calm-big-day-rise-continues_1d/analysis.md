---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5898 USD
---
## Findings
- **F1:** On the 547 days of its regime the book earned 49.8 bps a day against 40.0 bps for holding the same coin-days. 33.9 bps of it is the market's own rise: an average position of 1.13 times the coin's mean daily return. Only 16.0 bps is timing (t 0.82), so the book's edge over holding is mostly leverage on the rising-calm drift, not the idea.
- **F2:** The gain sits in a few days and a few windows. Without its 20 best days the book's mean falls from 49.8 to 3.2 bps a day. Windows w14 and w15 (2020) give 3.79 of the 4.85 summed daily return. Timing is negative in w4 (-0.58), w13 (-0.58) and w18 (-0.55). The book's daily return correlates 0.91 with the coin's.
- **F3:** In rising calm, the one-day swing-scaled rise does not continue over the next 1 to 3 days. Its slope on the excess return is negative at 1 day (t -0.66, 809 cases) and at 3 days (t -1.68 day-clustered, 261 cases on 153 days). The top third of the scaled rise is followed by -0.46 % over 3 days, against +1.36 % after the bottom third.
- **F4:** The continuation appears from about 5 days on. Over 5 days, the one-day scaled rise has a slope of 2.78 % per unit (t 1.85 day-clustered, 157 cases on 91 days; t 2.47 on up days only), with a top third at +3.65 % against -0.42 % for the bottom third. Over 10 days the slope t is 1.45 (78 cases on 45 days).
- **F5:** A rise spread over several days predicts the next days at least as well as a one-day rise. The 10-day swing-scaled rise gives the following slopes:
- **F6:** The 5-day swing-scaled rise over the next 5 days has a top third at +3.91 % against +0.99 % for the bottom third (t 3.51 on rises only, 1.48 day-clustered). The sign is not uniform:

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days` (from F3, F4): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing, the larger its rise over the next 5 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues` (from F5, F6): In a rising, calm market, the larger a coin's rise over the past 5 days measured in its usual daily swing, the larger its rise over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
