---
line: 7.c no effect
backtest: 058-02.g1_calm-range-bottom-keeps-falling_1d
idea tested: 058-02.g1_calm-range-bottom-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3904 USD
---
## Findings
- **F1:** In choppy calm markets the market does the opposite of the brief's pull to the middle and continues instead: the coin's 5-day excess return rises with where its close sits in its 20-day range, slope 0.0385 with t 2.33 over 82 independent cases (t 2.53 on the total return) and slope 0.0608 with t 2.04 over 10 days (41 cases), while in choppy agitated markets the same slope is flat (0.0054, t 0.18, 77 cases).
- **F2:** The bottom half of the range as a whole is where the fall happens: over 5 days in choppy calm markets, closes below the middle earn an excess return of -4.47 % against -0.24 % above it (Welch t -2.10, 35 against 47 cases); their total 5-day return averages -3.46 % and 57 % of them fall.
- **F3:** The test missed the effect because it graded the short only inside the bottom half, where there is no grading: there the slope is 0.0053 (t 0.08, 35 cases), and the recorded forecast, standardised over 60 days, gives a slope of t 0.17 (43 cases). The effect is between the halves, not within the lower one.
- **F4:** The fall rises in steps from the top of the range to its bottom: by range bucket, the 5-day excess return is +1.67 % at the top (17 cases), -2.33 % high-middle, -2.10 % middle, -5.67 % low-middle (t -2.20, 15 cases) and -4.88 % at the bottom (14 cases). Over 10 days it is -11.78 % low-middle (t -3.53) and -8.23 % at the bottom (t -2.01).
- **F5:** The continuation does not rest on one coin and holds in most years, but it is thin:
- **F6:** A longer range carries the same continuation: on a 40-day range the slope's t is 2.25 over 5 days (62 cases) and 2.10 over 10 days (30 cases), against 1.94 and 1.91 on a 10-day range.

## Ideas
- `058-02.g1.c1_calm-range-low-continues-down` (from F1, F2, F3, F4, F5): In a choppy, calm market, the lower a coin's close sits in its 20-day high-low range, all the way from its top to its bottom, the larger its fall over the next 5 days.
- `058-02.g1.c2_calm-long-range-slide` (from F1, F4, F6): In a choppy, calm market, the lower a coin's close sits in its 40-day high-low range, from its top to its bottom, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
