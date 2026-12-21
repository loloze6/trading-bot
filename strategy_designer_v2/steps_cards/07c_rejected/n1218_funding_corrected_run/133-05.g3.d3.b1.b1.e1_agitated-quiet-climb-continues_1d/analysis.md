---
line: 7.c no effect
backtest: 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d
idea tested: 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4264 USD
---
## Findings
- **F1:** The test found no effect. Over 949 cases on 567 days, the slope of the excess 5-day return on the forecast was 0.0028 with a day-clustered t of 0.19. The unusual move was -0.11 % per case (t -0.18), which is -0.009 of the coin's usual 5-day move of 11.92 %. The book's Sharpe of 0.95 is what holding the coins earns (Sharpe minus holding's: -0.002).
- **F2:** On the explore half, the situation itself is followed by gains above the coin's drift, whatever the size of the up day. These are non-overlapping grid cells of agitated days with a positive 20-day return and an up day. The mean excess was +1.42 % over 2 days (t 2.69, 336 cases), +1.74 % over 3 days (t 2.33, 228 cases), +4.60 % over 5 days (t 2.86, 116 cases) and +3.96 % over 10 days (t 1.64, 57 cases). The market continued the climb, and the test measured a ranking inside the climb rather than the climb itself.
- **F3:** On the same grid cases, a smaller up day is followed by a larger excess, and the effect strengthens with the horizon. The slope of the excess (in usual moves) on the smallness 1/(1+|z|) has a day-clustered t of 0.18 at 2 days, 0.59 at 3 days, 1.70 at 5 days (slope 1.13, 116 cases, 71 days) and 2.37 at 10 days (slope 0.90, 57 cases, 28 days). The slope on the recorded forecast gives t 1.75 at 5 days, and that forecast correlates 0.995 with the smallness. The plan's bet-based case selection at 5 days blurred a relation that shows on the plain grid and is clearest over 10 days.
- **F4:** By the size of the up day in usual daily moves (agitated, positive 20-day return, 5 days ahead), the excess is graded. It is +9.51 % (t 2.20, 27 cases) for rises of 0 to 0.3, +4.66 % (t 2.47, 46 cases) for 0.3 to 1, and +0.35 % (t 0.13, 32 cases) for 1 to 2.
- **F5:** The gradient rests on a few years. The smallest-tercile up days are followed by +43.0 % in 2017 (5 cases) and +19.3 % in 2019 (6 cases), against -0.6 % in 2020 (13 cases) and +5.5 % in 2021, where mid-sized days did better (+8.4 %). All terciles were negative in 2020.
- **F6:** The pattern does not appear in calm markets. The same situation gives a slope of -0.78 (t -1.47, 96 cases). Calm days with a small fall (z between -1 and -0.3) are followed by -2.87 % excess (t -3.35, 129 cases).
- **F7:** The relation is positive in all three trends but significant in none. The 5-day slope t is 0.86 in rising markets (72 cases), 1.73 in choppy (26 cases) and 0.67 in falling (18 cases), so no single trend carries it.

## Ideas
- `133-05.g3.d3.b1.b1.e1.c1_agitated-quiet-climb-ten-days` (from F2, F3, F4, F6): In an agitated market, while a coin's 20-day return is positive, the smaller its last up day is compared with its daily moves over the last 20 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
