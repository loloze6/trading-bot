---
line: 7.g patterns
backtest: 103-03_wide-down-day-rebound_1d
idea tested: 103-03_wide-down-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5021 USD
---
## Findings
- **F1:** The tested idea's grade is not in the bars. In rising agitated 5-day grid cases (115 cases, 4 coins), excess return over drift does not rise with the day's range against its 20-day mean range: Spearman 0.064 (p 0.53), and the widest quarter earns -1.2 % (t -0.44) against -0.5 % for the narrowest. Among down days alone, the Spearman by grid offset swings from -0.17 to +0.23 across the 5 offsets.
- **F2:** Rising agitated cases as a whole carry no excess. The mean 5-day excess is +0.25 % (t 0.18, 115 cases), and the sign depends on the window: w16 has +5.3 % (t 2.27, 50 cases), w17 has -7.5 % (t -3.02, 31 cases), and w14 and w15 are within ±2 %.
- **F3:** Nearness to the 20-day high was the only one of 9 graded variables with a Spearman p under 0.05 (rho 0.216, p 0.03, 101 cases, 5 days). It does not survive moving the grid: on the other four 5-day offsets rho is -0.02, -0.08, 0.08 and 0.10 (p ≥ 0.30). At 10 days rho is positive on all 10 offsets (0.03 to 0.32) but under p 0.05 on only 2, with about 50 cases each.
- **F4:** The nearness pattern does not hold across coins or windows. For ETH the half nearer the high earns less (+0.6 % against +2.1 %). In w17 both halves are negative (-6.9 % and -2.5 %). XRP's large gap (+25 % against -6.9 %) rests on 5 cases.
- **F5:** Its direction (closer to the recent high, more rise, in a rising market) repeats ideas the map already holds in rising agitated long (034-01, 034-01.b1, 034-01.e1). So even if it were real it would not be a discovery.
- **F6:** Other angles showed nothing that stands out after this many looks. Prior returns over 1, 5, 20 and 60 days have Spearman p ≥ 0.15. Close location in the day's range has p 0.26, 20-day volatility p 0.08, and its ratio to 60-day volatility p 0.46. Weekdays reach |t| ≤ 1.42 and years |t| ≤ 0.22.

## Ideas
- No ideas: The tested width grade, the forecast, the prior returns, close location, volatility, weekday, year, coin and window show no pattern beyond chance; the one candidate, nearness to the 20-day high, fails across grid offsets, coins and windows and repeats ideas the regime map already holds in rising agitated long.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
