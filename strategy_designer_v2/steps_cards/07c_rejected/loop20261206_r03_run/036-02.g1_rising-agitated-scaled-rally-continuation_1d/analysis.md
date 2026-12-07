---
line: 7.c no effect
backtest: 036-02.g1_rising-agitated-scaled-rally-continuation_1d
idea tested: 036-02.g1_rising-agitated-scaled-rally-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4004 USD
---
## Findings
- **F1:** In rising agitated markets, the tested situation earns almost nothing outside one year: 3-day scaled rallies (scaled 3-day return above 0) were followed by a mean excess 3-day return of +1.19 % (t 1.64, 269 cases, 174 days), but +2.90 % (t 2.72, 90 cases) of that came in 2017, and without 2017 the mean is +0.33 % (t 0.34, 179 cases, 103 days), with 2018 at -6.22 % (6 cases) and 2020 at -0.89 % (t -0.70, 43 cases).
- **F2:** The rally's size does not grade the gain: by quintile of the scaled 3-day return, the excess 3-day returns run +0.77 %, -0.29 %, -0.36 %, +0.75 %, +2.04 % (t 0.57 to 1.71, about 100 cases each), so the middle is negative, and the Spearman rank correlation of scaled rally size with the gain is only 0.088 at 3 days, 0.057 at 5 and -0.050 at 7.
- **F3:** Where the close sits against its 20-day high grades the 3-day gain much better than the rally's size: in rising agitated bars, the quintiles of close / 20-day highest close give -0.62 %, -2.14 % (t -1.90), +0.43 %, -0.77 %, +2.72 % (t 2.25, 112 cases, 83 days), with a Spearman of 0.115 at 3 days and 0.108 at 5 days, the largest of any measure tried (scaled rally 0.072, forecast 0.082).
- **F4:** Inside the tested situation, the continuation lives only where the rally has carried the close to its 20-day high: scaled 3-day rallies closing within 2 % of the 20-day high gained +2.73 % excess over 3 days (t 2.48, 117 cases, 88 days), while those still below it gained +0.00 % (t 0.00, 152 cases, 108 days).
- **F5:** A sharper, shorter rally also leads, though less clearly than the 20-day high: the top quintile of the 1-day return scaled by the 30-day mean range gained +2.42 % excess over 3 days (t 2.05, 100 cases, 70 days), while the other four quintiles ranged from -0.68 % to +0.94 % with no order, and the effect fades at 5 days (+1.65 %, t 1.02).
- **F6:** The effect is not specific to rising agitated markets, and it is weak in the other trends: the top scaled-rally quintile gained +1.98 % (t 1.61, 102 cases) in rising agitated and +1.94 % (t 1.89, 84 cases) in rising calm, against +0.23 % in falling agitated, +0.43 % in falling calm and -1.08 % in choppy agitated. Over 3 days, BTC (+1.38 %, t 1.97, 117 cases) and ETH (+1.69 %, t 1.34, 68 cases) carry it, and ATOM fades (-2.16 %, t -1.24, 31 cases).

## Ideas
- `036-02.g1.c1_scaled-rally-at-20-day-high` (from F3, F4, F1): In a rising, agitated market, a coin whose 3-day return is large against its 30-day mean daily high-to-low range keeps rising over the next 3 days, only while that rally has brought its close up to its highest close of the last 20 days, and the nearer the close sits to that 20-day high, the larger the further gain.
- `036-02.g1.c2_scaled-one-day-jump-continues` (from F5, F2): In a rising, agitated market, a coin whose 1-day return is large against its 30-day mean daily high-to-low range keeps rising over the next 3 days, and the larger that range-scaled one-day jump, the larger the further gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
