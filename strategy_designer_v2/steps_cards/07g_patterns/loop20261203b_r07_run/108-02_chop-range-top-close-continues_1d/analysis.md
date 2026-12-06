---
line: 7.g patterns
backtest: 108-02_chop-range-top-close-continues_1d
idea tested: 108-02_chop-range-top-close-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5469 USD
---
## Findings
- **F1:** Inside choppy agitated, the 20-day return grades the next 5 days better than the tested range position: coins above the median 20-day return beat those below by +6.85 % in excess return (Welch t 2.29, 102 cases, grid offset 0), and the same split points the same way on all five 5-day grid offsets (+4.8 % to +6.9 %, t 1.54 to 2.42).
- **F2:** That gap is consistent across subsets but not certain: coins with a positive 20-day return beat those with a negative one in all 5 coins (for example LTC +5.5 % vs −3.0 %, ZEC +2.1 % vs −3.4 %) and in all 4 years (2020: +2.4 % vs −5.8 %; 2021: +1.9 % vs −1.5 %), yet the day-clustered slope on the 20-day return's rank is only +2.76 % across its range (t 1.52, 115 cases, 75 days), and stays between +2.25 % and +3.05 % with any one window left out.
- **F3:** The grading is mostly a penalty on weakness, not a rising reward for strength: by tercile of the 20-day return, the excess return is −3.8 % (low), +5.9 % (mid) and +2.4 % (high, 38 to 39 cases each), and the top quintile (+2.0 %, t 0.70) is below the fourth (+6.9 %, t 1.58).
- **F4:** The 20-day-return grading belongs to choppy agitated: its rank slope there (+2.76 %, t 1.52) is the largest of the well-filled regimes, against +0.02 % in rising agitated (212 cases), +0.02 % in falling agitated (82) and −0.02 % in falling calm (158).
- **F5:** The tested measure does not grade: closes in the top fifth of the 30-day range earn −0.33 % excess over 5 days (t −0.16, 21 cases), while the 0.60 to 0.78 band earns +6.40 % (t 1.76); the book's forecast correlates −0.11 with the excess return, and closes at the very top of the day's own range do worse (−3.0 %, t −1.14).
- **F6:** Nothing else stood out among the 129 choppy agitated grid cases (mean excess +1.24 %, t 0.76): volume ratio, day width, 20-day volatility, 1-day and 5-day returns and weekday all give bins with |t| under 1.4 and no monotone order. The cost of 0.30 % per trade is small against the 5-day moves of several percent that separate the groups.

## Ideas
- `108-02.g1_agitated-chop-monthly-return-carries` (from F1, F2, F3, F4, F5): In a choppy, agitated market, the higher a coin's 20-day return, the more it rises over the next 5 days; coins coming off a 20-day fall rise least.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
