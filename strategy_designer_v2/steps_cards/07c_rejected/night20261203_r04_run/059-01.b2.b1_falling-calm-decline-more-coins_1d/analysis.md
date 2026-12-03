---
line: 7.c no effect
backtest: 059-01.b2.b1_falling-calm-decline-more-coins_1d
idea tested: 059-01.b2.b1_falling-calm-decline-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5743 USD
---
## Findings
- **F1:** Inside falling calm, the tested 14-day swing-scaled decline does not grade the next 5 days. On the 101 non-overlapping cases with a negative 14-day score, the slope of the 5-day excess return on that score has t 0.27, and on all 156 cases t 0.80. The z14 buckets do not order: (-1.5,-1] gives +0.26 % and (-0.5,0] gives -2.54 %. Step 5 measured t -1.17 on 697 cases.
- **F2:** Within falling calm, the decline that grades the next 5 days is the last 3 to 5 days, not the last 14. With z5 (the 5-day return over the 30-day swing times √5), the slope on the 5-day excess has t 2.46 on 156 cases, and t 2.73 on the 85 cases below zero. With z3 it has t 3.38 on 156 cases and t 2.63 on 85. In both, a positive slope means a deeper short decline is followed by a deeper excess fall.
- **F3:** Sorted into z5 quartiles in falling calm, the deepest quarter of 5-day declines is followed by a 5-day excess of -3.41 % (t -2.36, 39 cases) and a total move of -1.94 %. The highest quarter is followed by +0.07 % excess and +1.43 % total. The deep short decline is the one place where the total move, and not only the excess, points down by more than the 0.32 % trade cost.
- **F4:** The short-lookback grading does not carry to 10 days: the slope of the 10-day excess has t 1.05 on z3 and t -0.08 on z5 (77 cases). The effect is a 3-to-5-day continuation.
- **F5:** The continuation is concentrated in 2018 and 2019. Cases with z5 < 0 have a 5-day excess of -3.5 % (44 cases) in 2018 and -3.6 % (21) in 2019, against +4.6 % (9) in 2020 and +4.4 % (5) in 2021. The z5 slope is t 1.88 in 2018 and t 0.91 in 2019, and negative in 2016 and 2021. By coin, BTC (-2.5 %, 25 cases), LTC (-2.1 %, 42) and XMR (-3.6 %, 12) carry it. ADA and XRP have only 2 and 4 cases.
- **F6:** Calm is where declines continue, and agitated is where they reverse. The 5-day excess is -1.07 % (t -1.57, 181 cases) in falling calm and +1.71 % (t 1.86, 95 cases) in falling agitated.
- **F7:** In falling calm, the 5-day excess depends on how long the falling trend has lasted, but not steadily. It is +0.43 % in the first 20 days of the falling trend, -5.19 % (t -3.26, 33 cases) at 60 to 80 days, and back to +0.46 % after 80 days. No graded lever comes from it.
- **F8:** The tested book's size cannot pay. Its total move per case is +0.10 %, 0.3 times the 0.32 % cost of a trade. Its unusual move is +0.47 % with t 0.69 over 368 days. A short drawing on F3's deepest declines would capture a total move about 6 times that cost.

## Ideas
- `059-01.b2.b1.c1_falling-calm-5-day-slide-continues` (from F1, F2, F3, F4, F6, F8): In a falling, calm market, the further a coin's 5-day return has fallen below zero, measured in units of its own 30-day daily swing, the larger its fall over the next 5 days.
- `059-01.b2.b1.c2_falling-calm-3-day-drop-continues` (from F2, F4, F5, F6): In a falling, calm market, the further a coin's 3-day return has fallen below zero, measured in units of its own 30-day daily swing, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
