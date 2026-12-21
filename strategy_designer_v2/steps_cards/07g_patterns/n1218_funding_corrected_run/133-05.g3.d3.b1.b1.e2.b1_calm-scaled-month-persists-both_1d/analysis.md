---
line: 7.g patterns
backtest: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d
idea tested: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4282 USD
---
## Findings
- **F1:** The tested measure shows no effect. On the 20-day grid, the sign of the scaled 20-day return times the next 20 days' excess return averages −0.0095 in choppy (t −0.26, 69 cases, 40 days), +0.0226 in falling (t 0.60, 77 cases, 33 days) and +0.0634 in rising (t 1.72, 109 cases, 49 days). In the calm regime alone, the five quintiles of the scaled return give excess moves from −0.113 to −0.004 with no order. The persistence does not live in any one regime.
- **F2:** The same check over 5 days is also inside noise. The scaled 5-day return times the next 5 days' excess return averages +0.0098 (t 1.52, 1050 cases, 356 days). The top quintile's next 5 days are +2.14 % (t 1.64, 216 cases), and the other quintiles do not rise in order (−0.65 %, +0.20 %, −0.76 %, +0.21 %).
- **F3:** A one-day fall scaled by the coin's 20-day swing is followed by a next-day rise, graded across all regimes. The negative scaled day times the next day's excess return averages +0.0037 (t 2.57, 5292 cases, 1794 days). Days between −2.5 and −1.5 swings are followed by +1.22 % (t 2.53, 234 cases, 140 days).
- **F4:** That next-day rebound sits in the choppy trend: +0.0092 (t 2.68, 1339 cases, 798 days), against +0.0034 in falling (t 1.72) and +0.0008 in rising (t 0.42). It is about 2.7 standard errors after more than 40 groupings, and it repeats ideas the map already holds in choppy long ("choppy volume graded fall rebound", "choppy heavy volume fall rebound", "wide day low close rebound").
- **F5:** Neither weekday nor short-side angles show anything. Every weekday's next-day excess return is within t ±1.7 (Friday +0.43 %, t 1.61; Thursday +0.31 %, t 0.91). Days above +2.5 swings are followed by −0.49 % (t −0.83, 134 cases), so the empty choppy-agitated short cell gets no support.
- **F6:** The book's small gain came from the falling-calm days and was spread over both sides. It made +0.096 % a coin-day in falling calm (1300 coin-days) against −0.056 % in rising calm (640). Longs averaged +0.037 % and shorts +0.028 % a coin-day. Its sign changed from year to year (2017 −0.30, 2018 +1.22, 2019 −0.45, 2020 −0.27, 2021 +0.66 summed).

## Ideas
- No ideas: Across regimes, quintiles, 1-to-20-day horizons, scaled one-day shocks, weekdays and the book's sides and years, the only pattern near significance is the choppy next-day rebound after a scaled fall (F3, F4, t 2.68 among more than 40 angles), and the regime map already holds it in choppy long; none of the angles touch the brief's funding theme, since these bars carry no funding.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
