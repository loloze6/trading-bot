---
line: 7.g patterns
backtest: 050-01.b1_calm-downtrend-fall-continuation-more-coins_1d
idea tested: 050-01.b1_calm-downtrend-fall-continuation-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4571 USD
---
## Findings
- **F1:** The scaled 7-day move does not grade the fall that follows in falling calm markets. Across the 262 non-overlapping 3-day cases in the regime, the excess short return has a slope of -0.68 % per standard deviation of the scaled move (t -1.04, day-clustered). On falls alone (151 cases) the slope is -0.86 % (t -0.87). The quintiles are not monotone: the largest falls +2.95 % (t 2.15), then +0.18 %, 0.00 %, small rises +2.69 % (t 2.84), the largest rises -0.97 %. This is the reverse of the grading the idea and the brief claim.
- **F2:** Being short in any falling calm 3-day cell earns only the downtrend itself, and not reliably. The mean excess short return is +0.62 % (t 1.17, 306 cases on 160 days). It splits by coin: BTC +0.85 % (t 1.38, 97 cases), LTC +1.22 % (t 1.98, 144 cases), XMR -0.35 % (38 cases), XRP -2.04 % (t -1.93, 21 cases).
- **F3:** The time a coin has spent in the falling calm regime is the strongest grade found, but it does not stand out from chance:
- **F4:** A wide day relative to the 30-day swing ends better for the short in its top tercile, +2.05 % (t 2.29, 87 cases), against +0.30 % in the bottom tercile. The graded slope is only +0.34 % per standard deviation (t 0.66), so it is not a graded effect.
- **F5:** The book's in-regime next-day return is carried by two windows, w8 (+15 bps a day, 193 days) and w9 (+51 bps, 220 days). It is negative in w10, w12, w13, w14 and w18 (-11 to -19 bps a day, 20 to 203 days each). That matches its Calmar of 0.07 against the 0.75 required.
- **F6:** Weekday and hour show nothing beyond noise. The book's next-day return alternates between about +40 and -30 bps by weekday, with 130 to 136 days each and no coherent pattern. Among the seven 3-day weekday cells, the best t is 2.22 and another is -1.40, which is what chance gives over seven groups.

## Ideas
- No ideas: I examined 10 bar features in quintiles at 3 and 7 days, weekday, coin, window, and graded slopes split by period and by coin, which is about 35 angles. No pattern in falling calm shorts reaches a t that stands out at that number of looks. The best one, the regime's age (F3), is t 1.62 overall and holds in only one half of the windows. It would also largely repeat the calm-decline-depth and long-run-break shorts the map already holds in falling calm.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
