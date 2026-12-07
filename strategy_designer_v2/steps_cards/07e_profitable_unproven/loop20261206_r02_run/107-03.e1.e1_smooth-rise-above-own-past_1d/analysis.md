---
line: 7.e profitable but not proven
backtest: 107-03.e1.e1_smooth-rise-above-own-past_1d
idea tested: 107-03.e1.e1_smooth-rise-above-own-past
step 5: mismatch
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4341 USD
---
## Findings
- **F1:** Just over half of the book's gain is the coin's own rise, not timing. On the 1422 rising calm coin-days, the position times the coin's return earns 22.1 bps a day. Of that, 12.1 bps is the market part (position times the coin's all-window drift) and 9.96 bps is timing, and the timing cannot be told from 0 (t 1.84).
- **F2:** The book is long almost every day of the regime whatever the signal says. The forecast never falls below 5 inside rising calm (its median is 5.0), because the -10 offset is clipped. 93.4 % of regime days hold a long position, with a mean allocation of 0.38. Step 5 found only 28 % of active bars where the measure stands above its usual level.
- **F3:** The idea's own measure does predict, unlike the book's flat floor. The measure is the 20-day return in 20-day swings, standardised against its prior 60 days. Its day-grouped t on excess returns is 2.53 at 3 days (338 cases, 198 days), 2.59 at 5 days (198 cases, 115 days) and 2.83 at 10 days (98 cases, 56 days).
- **F4:** The predictive part is the measure standing above its own past, not its raw level, how far the coin has risen, or the brief's share of up days. With the raw measure in the same regression, the standardised one keeps t 2.18 and the raw one drops to t -0.22. Over 3 days, the 20-day return alone gives day-grouped t 1.23 and the 20-day up-day share gives t 1.10. With the 20-day return held equal, the up-day share has t 0.19.
- **F5:** Excess 3-day returns rise with the forecast, but the gain sits only in the top quartile. The top forecast quartile (mean forecast 9.4) earns +2.15 % against -0.53 %, -1.00 % and -0.24 % for the three quartiles at or near the floor of 5. Across quintiles of the raw measure, excess 3-day returns run from -1.51 % (t -1.96) to +1.95 % (t 2.08) and +1.34 %.
- **F6:** The book's profit is concentrated in a few coins, one year and a few days. Of 31,071 bps summed over regime-day book returns:
- **F7:** The effect is weak and uneven when split by year or coin. The raw measure's slope is positive in 2016, 2017, 2020 and 2021 and negative in 2019. None of these years has a t above 1.5. Among coins, only ETH (t 1.79) comes close to 2.

## Ideas
- `107-03.e1.e1.e1_swing-scaled-climb-above-own-range` (from F3, F4, F5, F2): In a rising, calm market, the further a coin's 20-day return measured in its own 20-day daily swings stands above where that measure has been over the past two months (in units of its two-month spread), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
