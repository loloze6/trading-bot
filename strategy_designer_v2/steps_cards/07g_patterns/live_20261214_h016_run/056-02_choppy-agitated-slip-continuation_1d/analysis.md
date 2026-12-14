---
line: 7.g patterns
backtest: 056-02_choppy-agitated-slip-continuation_1d
idea tested: 056-02_choppy-agitated-slip-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3864 USD
---
## Findings
- **F1:** In the choppy agitated regime, the coins' next-day return is +2.67 % on Tuesdays and -0.95 % on Thursdays. Measured over all the regime's coin-days (85 and 84 per weekday), the Tuesday t is 3.5 and the Thursday t is -1.77. I read seven weekdays, and coin-days that fall on the same date are not independent. Only the Tuesday pattern clears chance, and it favours a long position, which is outside this research's short side.
- **F2:** On the regime's non-overlapping grids, a deeper 20-day fall comes before only slightly weaker drift-removed returns, and only at short horizons. The Spearman is 0.14 at 5 days (113 cases, p 0.13) and 0.22 at 10 days (58 cases, p 0.10). At 20 days the sign reverses (-0.12, 26 cases). Coins down over 20 days show no drift-removed weakness at 5 days (-0.87 %, t -0.38 by day, 45 days) or at 10 days (+0.49 %, t 0.11).
- **F3:** The regime's coin-days that were down over 20 days were followed by a drift-removed +2.4 % over 20 days (301 coin-days). Those that were up were followed by +18.4 % (189 coin-days). Down coins lagged up coins, but they did not fall below their usual drift. These 20-day spans overlap, so the gap is not counted as independent evidence.
- **F4:** The range relative to its 20-day mean has a 10-day Spearman of 0.31 (58 cases, p 0.018). The bottom half of the range is followed by -2.3 % (t -0.72 by day, 23 days). This is the strongest of roughly 18 feature-by-horizon readings. With that many readings, a p of 0.018 is what chance alone would produce, and the short side it would point to has no reliable mean.
- **F5:** The regime's evidence is thin and uneven. It covers 603 coin-days (7.2 % of all coin-days) and only 26 non-overlapping 20-day cases across 8 windows, ranging from +43.8 % in w4 to -25.3 % in w11. The 20-day grid shows mostly positive drift-removed returns: the whole-regime 5-day mean is +1.07 % (t 0.82) and the 10-day mean is +1.09 % (t 0.48).

## Ideas
- No ideas: I looked at the past 5-, 20- and 60-day returns, the swing and its change, the daily range, the close location, the distance from the 20-day high and low, volume, the weekday, and the window, over 5, 10 and 20 days. No pattern on the short side of choppy agitated markets stands out from chance: the only clear readings are a long-side Tuesday effect and a range reading that is weak once the number of angles is counted. The brief's claimed weakness is not in these bars, because coins down over 20 days in this regime did not trail their usual drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
