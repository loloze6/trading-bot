---
line: 7.c no effect
backtest: 042-01.d1_lower-half-close-rebound_1d
idea tested: 042-01.d1_lower-half-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4028 USD
---
## Findings
- **F1:** On the explore half's falling-agitated bars (452 cases, 1-day horizon), the close's place in its range barely graded the next day. The lowest-close fifth gained +0.88 % over the coin's drift (t 1.78) and the highest-close fifth lost -0.60 % (t -1.85). The slope on lowness had t 2.04, but the recorded forecast's slope fell to t 1.26 once cases on the same day were taken together (150 days). With the verdict's pooled t at -0.51 on every window, the plain low-close effect does not survive.
- **F2:** What the market rewarded in falling agitated markets was the size of the day's fall, not the close's place. The fifth of days with the deepest fall against the coin's 60-day swing (z from -1.47 to -0.38) rose +2.09 % the next day (t 4.29, 75 cases), while the other fifths ranged from -0.45 % to +0.58 %. The slope of the next day on the clipped fall had t 4.02, and t 2.88 with each day's cases taken together (150 days). In raw returns, the bottom fifth of prior-day returns (-13 % to -2.6 %) rose +1.47 % (t 3.30).
- **F3:** Combining the two, the day's fall in swings times the close's distance from the high grades the rebound. Its slope had t 3.94 (t 2.73 by day), and its top quartile rose +1.52 % the next day (t 3.56, 94 cases) against -0.01 % to +0.19 % for the other three quartiles. Its correlation with the next day was positive on all 5 coins (0.13 to 0.34) and in 3 of 4 windows (w13 0.27, w14 0.51, w17 0.15; w10 -0.08 on 27 cases).
- **F4:** A low close paid only on down days and on wide days. Lowest-close fifths on down days rose +0.95 % (t 1.82, 84 cases), against -0.07 % on up days (7 cases). On the widest third of days, lower-half closes rose +1.14 % against -0.59 % for upper-half closes (correlation 0.22), while on the narrowest third the gap was +0.39 % vs +0.16 % (correlation -0.06).
- **F5:** The low-close rebound was not specific to the regime. Outside falling agitated markets, the lowest-close fifth rose +0.49 % the next day (t 2.54, 924 cases), and the gradient fell steadily to -0.32 % for the highest fifth. The effect is a 1-day one only: over 5 days the slope on lowness reversed (-8.3 %, t -2.22, 91 non-overlapping cases).
- **F6:** The tested idea's total move per case, +0.14 %, was 0.4 times the 0.33 % cost of a trade. The cases of F2 and F3 move +1.5 % to +2.1 % per case over a day, 4 to 6 times that cost.

## Ideas
- `042-01.d1.c1_deep-fall-low-close-rebound` (from F2, F3, F4, F6): In a falling, agitated market, the larger a coin's fall on the day measured against its usual daily swing, and the nearer its close sits to the day's low, the larger its rise over the next day.
- `042-01.d1.c2_wide-day-low-close-rebound` (from F1, F4, F6): In a falling, agitated market, the lower a coin's close sits below the middle of that day's high-low range, the larger its rise over the next day, only while the day's range is wide against the coin's usual daily swing, and more so the wider it is.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
