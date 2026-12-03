---
line: 7.g patterns
backtest: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation_1d
idea tested: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4056 USD
---
## Findings
- **F1:** In rising agitated bars on the 5-day grid (274 cases, 5 coins, windows w1–w18), the mean 5-day excess return over the coin's drift is +0.18 %, against +1.06 % in rising calm (203 cases), so the regime gives a short book no general downside to work with.
- **F2:** The tested forecast does not sort the next 5 days in rising agitated bars: the deepest shorts (forecast ≤ -10, 11 cases) were followed by +3.17 % excess, while the moderate bins (-10 to -5, 40 cases; -5 to 0, 47 cases) were followed by about -3.3 %, the reverse of a graded effect; this matches step 5's failed supporting check (-0.039).
- **F3:** On the weak side, short-side excess returns are positive but cannot be told from 0: after a 3-day fall +1.41 % (t 0.83, 90 cases, 60 days), after a 10-day fall +1.09 % (t 0.70, 82 cases), and in the lower half of the 20-day range +0.23 % (t 0.15, 87 cases); inside these cases the depth of weakness does not grade the fall (Spearman between -0.10 and +0.08, every p > 0.35).
- **F4:** The apparent continuation of 3-day and 10-day returns and of the 20-day range position (Spearman +0.16, +0.15, +0.16 on grid offset 0, p ≈ 0.01–0.02) does not survive a shifted grid: on offsets 1 to 3 it is between -0.04 and +0.05, it is negative in ETH (-0.18) and in 2018–2020, and it is carried by 2021 (+0.26, 123 cases).
- **F5:** Volume growth over the past month against the month before leans toward smaller rises in rising agitated bars, consistently on all five grid offsets (Spearman -0.06 to -0.14, best p 0.12, 121 cases), but no single reading reaches significance, and among cases after a 3-day fall it gives -0.16 (p 0.32, 41 cases). This is the brief's own long-side theme, weak, and no short-side signal.
- **F6:** The weekday split in rising agitated bars (Saturday -1.80 %, Sunday -2.74 %, Thursday +3.49 % excess, 37–44 cases each) is one of many angles looked at, and with about 40 cases per day it does not stand out from chance.

## Ideas
- No ideas: Across returns over 1, 3, 10, 20 and 60 days, range position, distance from the high, volatility ratios, volume growth, close position, streaks, weekday, year and coin, no pattern in rising agitated markets gives a short-side fall that is graded, stable across grid offsets and coins, and distinguishable from chance after this many looks (F3–F6); the brief's short theme has no supported follow-up in these bars.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
