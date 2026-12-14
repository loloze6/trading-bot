---
line: 7.g patterns
backtest: 037-01.b1.b1_agitated-chop-falls-continue_1d
idea tested: 037-01.b1.b1_agitated-chop-falls-continue
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3943 USD
---
## Findings
- **F1:** In choppy agitated markets, the 10-day excess return over the coin's normal drift was on average positive, which is the opposite of the short side: +1.09 % over 63 non-overlapping cases, and +1.07 % over 5 days (t 0.82, 122 cases). The 5-day fall in swing units did not grade what followed: slope t 0.35 at 10 days, -0.24 at 5 days, -0.45 at 3 days. This matches step 5's no effect (slope t -0.38, unusual move -0.46 % with t -0.27).
- **F2:** The book lost on almost every trade. It made 134 trades with a mean net result of -8.84 % and only 22 % winners, and losses did not grade with the entry forecast: -10.44 %, -6.95 % and -9.17 % by tercile of the forecast's size. Its losses sit mostly in w17 (summed daily returns -0.51), w4 (-0.40) and w15 (-0.22), against +0.16 in w11.
- **F3:** Some choppy-agitated measures reached a t near 2, but none clearly beat chance given the number of tests. The 5-day volume surge against its 60-day mean had t 2.36 at 5 days (60 cases) and 2.02 at 10 days (34 cases). The 60-day range position had t 2.06 at 3 days (95 cases). That is about 3 of roughly 33 feature-and-horizon tests (11 measures × 3 horizons). Their slopes are positive, so they point to rises after high volume or high closes, not to falls on the short side. They also rest on 34 to 95 cases from at most 7 coins.
- **F4:** Choppy-agitated cases are few and the results are unstable across years and weekdays. The 10-day excess return by year was +14.7 % in 2017 (8 cases), -4.8 % in 2018 (6), -4.3 % in 2019 (6), +0.6 % in 2020 (23) and -0.5 % in 2021 (20). By weekday, the means changed sign with only 6 to 13 cases each, so there is no stable short-side pattern to build on.

## Ideas
- No ideas: Across 11 measures (the fall in swing units over 1, 3, 5 and 10 days, the 20- and 60-day range position, the close within the day's range, the upper shadow, the volume surge, the volatility ratio, and the distance to the 20-day high), 3 horizons, the years, the weekdays and the book's trades, no pattern in choppy agitated markets supports a short position beyond chance. The few slopes with a t near 2 point to rises, rest on 34 to 95 cases, and are about what 33 tests would produce by chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
