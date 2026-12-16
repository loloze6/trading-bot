---
line: 7.c no effect
backtest: 100-02.g1_calm-uptrend-fall-short-week_1d
idea tested: 100-02.g1_calm-uptrend-fall-short-week
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4049 USD
---
## Findings
- **F1:** Over the plan's 5 days, falls in a rising calm market were followed by rises, not declines. On the grid (one case per 5-day cell), the slope of the short-side excess return on the fall's size in usual moves was -0.0199 (t -1.35, 169 cases). Its mean excess was -0.88 % (day-summed t -0.69). Falls of 0.6 to 1.25 usual moves had a mean short excess of -2.74 % and a total of -3.82 % (54 cases). Falls of more than 2 usual moves had -1.98 % (7 cases). This agrees with step 5's unusual move of +0.17 % (t 0.29, 360 days).
- **F2:** The fall's grading turns the idea's way only at weeks. The slope of short excess on the fall's size was negative at 1 to 5 days (t -1.07, -0.57, -1.51, -1.35) and positive at 10 days (+0.041, t 1.57, 92 cases) and 20 days (+0.081, t 1.33, 52 cases). At 20 days, falls of 1.25 to 2 usual moves were followed by a short excess of +8.92 % (total +4.32 %, 7 cases), and falls under 1.25 usual moves by -6.08 % and -5.77 % (44 cases). This fits the brief's "brief rebound first, then a slide over weeks", but the cases are few.
- **F3:** A larger fall over 5 days, measured in usual moves, was followed by a larger decline over the next 20 days. On every rising calm regime bar, the slope of short excess on the 5-day return in usual moves was -0.057 (t -2.14 clustered by day, 37 days). The 3-day version gave -0.060 (t -1.90). At 5 and 10 days the same slopes were weak (t -1.11, -0.79).
- **F4:** The further a coin closed below its 20-day high, the more it declined over the next 20 days. The slope of short excess on the close's distance from its 20-day high was -0.875 (t -2.74, 37 days). The quartile furthest below the high had a short excess of +7.24 %, and the quartile nearest the high -11.70 % (14 cases each). At 5 and 10 days the same slope was flat (t -0.37, -0.68).
- **F5:** Over 5 to 10 days, the market in the rising calm regime mostly carried on up after strength. The quartile with the largest 3-day gain had a short excess of -3.72 % at 5 days and -4.97 % at 10 days. A one-day return's slope over all regime bars was -0.029 at 5 days (t -1.91, 113 days), meaning up days were followed by further rises. That is the long side, outside this research's short box.
- **F6:** Close location could not be tested. Of the falls of more than 1.25 usual moves, 22 closed in the lowest third of the day's range at 5 days and 0 in the top third, so the brief's claim about close location has no cases.
- **F7:** At the tested horizon, cost settles it. Per case the total move was -0.54 %, which is -1.8 times the 0.30 % cost of a trade, and the book's Sharpe was -1.10. At 20 days the moves in F2 and F4 (4 % to 12 %) are many times that cost.

## Ideas
- `100-02.g1.c1_calm-uptrend-fall-three-week-slide` (from F2, F1, F7): In a rising, calm market, the larger a coin's one-day fall measured in its 30-day usual daily moves, the larger its decline over the next 20 days.
- `100-02.g1.c2_calm-uptrend-weekly-fall-slides` (from F3, F7): In a rising, calm market, the larger a coin's 5-day fall measured in its 30-day usual daily moves, the larger its decline over the next 20 days.
- `100-02.g1.c3_calm-uptrend-drop-from-high` (from F4, F7): In a rising, calm market, the further a coin's close has fallen below its highest close of the past 20 days, the larger its decline over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
