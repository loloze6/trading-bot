---
line: 7.c no effect
backtest: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins_1d
idea tested: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3828 USD
---
## Findings
- **F1:** In falling agitated markets, ordinary rises (0 < day's return / 30-day swing ≤ 1) were not given back. The next day the coin rose further: +0.30 % unusual move (t 0.92, 148 cases). Over the next 3 days it rose +2.36 % (t 2.66, 50 non-overlapping cases), and over 5 days +4.58 % (t 2.73, 25 cases). This is the opposite of the tested short, and it builds over the days after the rise.
- **F2:** The grading the idea claims is absent. Within falling agitated, the slope of the next-day unusual move on the swing-scaled rise was +0.31 % per swing (t 0.66, 192 rises). Next-day means were +0.09 % (t 0.22, 97 cases) for rises under half a swing and +0.69 % (t 1.27, 51 cases) for rises of half to one swing. Larger rises led to slightly larger continuation, not a larger give-back.
- **F3:** No situation tied to the rise produced a short-side move worth acting on. The rises that came after the weakest prior 5 days (lowest tercile) moved −0.54 % the next day (t −0.95, 49 cases). Rises closing near their low (lowest close-location tercile) moved −0.13 % (t −0.24, 49 cases). Rises with the largest upper wick moved −0.15 % (t −0.28, 50 cases). Over 3 days, every one of these groups was positive, from +1.66 % to +2.83 %.
- **F4:** Every day of falling agitated leaned up, not down. All five quintiles of the prior 5-day swing-scaled return had positive next-day unusual moves (+0.09 % to +1.26 %; middle-upper quintile t 2.19, 66 cases). Down days of one to two swings were followed by +2.05 % (t 2.42, 20 cases).
- **F5:** The give-back the brief describes appears in other regimes, which are outside this research's box. Ordinary rises were followed by −0.94 % the next day in choppy agitated markets (t −2.27, 176 cases) and by −0.56 % in falling calm markets (t −2.24, 362 cases).
- **F6:** The book's size cannot cover a trade. Per case the total move was −0.23 % against a cost of 0.31 % per trade (−0.7 times the cost), and the unusual move was −0.12 % (t −0.47, 362 days). The book's Sharpe was −1.29.
- **F7:** The tested short's failure was not driven by a single coin or year. Falling agitated ordinary rises were followed by non-negative next-day moves on every coin: BTC +0.09 % (63 cases), XMR +0.71 % (33), ATOM +0.62 % (21), ZEC +0.05 % (31). By year: 2018 +1.95 %, 2019 −0.00 %, 2020 +0.82 %, 2021 −0.06 %.

## Ideas
- No ideas: In falling agitated markets, ordinary rises are followed by continuation rather than a give-back (F1, F2, F7), no variant of the situation shows a short-side move with any weight (F3, F4), and the give-back exists only in choppy agitated and falling calm markets, which are outside this research's box (F5); the theme's effect is not in the data for falling agitated shorts.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
