---
line: 7.c no effect
backtest: 092-01_falling-market-spike-day-two-rise_1d
idea tested: 092-01_falling-market-spike-day-two-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4040 USD
---
## Findings
- **F1:** My own count of the tested situation disagrees with the test. In the falling profile, rises of at least 2 usual moves (the day's return over its 20-day standard deviation, from closes) were followed by a day-two excess return of +2.96 % (t 2.39, 54 cases). The test found +0.40 % (t 0.84, 261 cases). My count covers only bars with 60 days of trend inside a window and the explore half, so the test's extra cases come from the windows' first 60 bars and the check half, and those dilute the effect.
- **F2:** The day-two gain is graded by the rise's size. In the falling profile it is -0.07 % (t -0.22, 735 cases) after rises of 0 to 1 usual moves, +0.72 % (t 1.41, 151) after 1 to 2, +2.04 % (t 1.52, 44) after 2 to 3, and +6.56 % (t 3.01, 11) after 3 or more. Across rises of 2 or more, the correlation between the rise's size and the day-two return is +0.18.
- **F3:** The continuation is late and lasts several days. On day one after a large rise in a falling market, the excess return is only +0.37 % (t 0.27, 54 cases) and falls with the rise's size (correlation -0.16). From the close of the day after the rise, the excess return is +3.21 % over 2 days (t 2.11), +3.63 % over 3 days (t 2.20) and +4.74 % over 5 days (t 2.19, 53 cases).
- **F4:** The effect is strongest in a falling market. After large rises, the day-two excess return is +2.96 % (t 2.39) in falling, +2.78 % (t 1.50, 35 cases) in choppy, and +0.96 % (t 0.64, 105 cases) in rising.
- **F5:** The effect is not broad, either across coins or across years.
- **F6:** The day after the rise matters but does not decide it. The day-two return is +5.04 % (t 1.78, 22 cases) when the day after the rise closes up, and +1.53 % (t 2.03, 32 cases) when it closes down.

## Ideas
- `092-01.c1_falling-spike-delayed-multiday-continuation` (from F1, F2, F3, F4): In a falling market, a one-day rise that is large against the coin's usual daily moves is followed by a further rise over the next five days, counted from the close of the day after the rise. The larger the rise in usual daily moves, the larger that five-day gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
