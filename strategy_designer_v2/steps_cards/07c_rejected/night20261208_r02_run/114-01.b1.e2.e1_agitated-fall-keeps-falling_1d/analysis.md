---
line: 7.c no effect
backtest: 114-01.b1.e2.e1_agitated-fall-keeps-falling_1d
idea tested: 114-01.b1.e2.e1_agitated-fall-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4015 USD
---
## Findings
- **F1:** Agitated 28-day falls did not carry on at any horizon. On the 28-day grid the excess return in the fall's direction was -2.9 % (t -0.40; 43 cases, 20 days), at 14 days -0.6 % (t -0.18) and at 7 days +0.5 % (t 0.33), which matches the verdict's -1.8 % (t -0.54).
- **F2:** The deeper agitated falls turned up rather than continuing. The deeper half's excess return was -6.2 % against +6.0 % for the shallower half over 28 days (t -0.87 and 0.64), and -2.6 % against +0.3 % over 7 days (t -1.37). The plan's graded short was therefore sized up where the market was mildly rebounding.
- **F3:** The mirror side in the same agitated regime did carry on. After a 28-day rise, the excess return in the rise's direction was +18.7 % over the next 28 days (t 2.24; 47 cases, 21 days), +6.9 % over 14 days (t 1.63) and +4.1 % over 7 days (t 2.27; 222 cases, 110 days).
- **F4:** In agitated bars as a whole, the signed size of the 28-day move ranked the next move in the same direction. The Spearman correlation between the vol-scaled 28-day return and the forward excess return was 0.20 at 28 days, 0.10 at 14 days and 0.09 at 7 days. Within rises alone the larger half was not stronger (+9.6 % against +21.7 % at 28 days; Spearman -0.11).
- **F5:** In calm markets the pattern flipped. Calm 28-day rises gave -3.8 % over 28 days (t -0.53) and calm falls gave +8.0 % in the fall's direction (t 1.21), so the continuation of rises belongs to the agitated regime.
- **F6:** The brief's smoothness grading was not in the data. Over 28 days the jumpiest tercile continued most, +9.6 % (t 2.03), against +4.3 % for the smoothest (t 0.83). In agitated rises the jumpy half also beat the smooth half over 7 days (+4.5 %, t 2.06, against +2.5 %, t 0.98).
- **F7:** The agitated rise continuation depends on the period and the coin.

## Ideas
- `114-01.b1.e2.e1.c1_agitated-rise-keeps-rising` (from F3, F4, F1, F5): In an agitated market, the more a coin has risen over the past 28 days, the more it keeps rising over the next 28 days.
- `114-01.b1.e2.e1.c2_agitated-rise-one-week-carry` (from F3, F4): In an agitated market, the more a coin has risen over the past 28 days, the more it keeps rising over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
