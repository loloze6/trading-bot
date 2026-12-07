---
line: 7.g patterns
backtest: 103-02.d1.b1_wide-day-uptrend-more-coins_1d
idea tested: 103-02.d1.b1_wide-day-uptrend-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3813 USD
---
## Findings
- **F1:** The tested width measure has no grade inside rising agitated markets: on 358 non-overlapping 5-day cases, the drift-adjusted 5-day return falls slightly from the narrowest fifth (+1.30 %, t 1.00) to the widest fifth (-1.69 %, t -0.85), with a rank-slope t of -1.01 clustered by day. This agrees with step 5's no-effect verdict (slope t -0.55).
- **F2:** The book's profit is not timing. All 358 rising agitated cases together earn +0.03 % beyond the coin's drift over 5 days (t 0.04), and step 5 sizes the unusual move at +0.09 % (t 0.11), 0.3 times the 0.33 % cost of a trade. The Sharpe of 1.03 is carried by the coins' drift in this regime (total move +0.80 %, of which +0.71 % is drift).
- **F3:** Nearness to the 20-day high is the strongest pattern found, and it is still not distinguishable from chance. Cases closing at their 20-day high (top fifth, mean distance -0.1 %) gain +3.47 % beyond drift over 5 days (t 1.96, 60 cases), against -0.75 % in the deepest fifth. The rank-slope t is 1.45, and this repeats the rising-market nearness-to-high and continuation books the map already holds (034-01, 034-02, 103-02.d1.e2).
- **F4:** The other recent-return measures are no stronger. The 5-day return has a rank-slope t of 1.57 (bottom fifth -3.13 %, top two fifths +2.47 % and +1.19 %), the 10-day return 1.15 and the 20-day return 0.58. Each of these is a momentum continuation already listed in rising agitated.
- **F5:** Nothing else shows a grade:

## Ideas
- No ideas: Across about eleven measures, the weekday split and roughly 55 quintile bins on 358 cases in rising agitated markets, no pattern outside the tested idea reaches a clustered t of 2. The best one, nearness to the 20-day high with t 1.45 to 1.96, repeats momentum books the regime map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
