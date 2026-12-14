---
line: 7.c no effect
backtest: 103-03.b2_stretch-age-ten-day-rebound_1d
idea tested: 103-03.b2_stretch-age-ten-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4086 USD
---
## Findings
- **F1:** The stretch's age does not grade the rebound: on the non-overlapping grid inside falling agitated, the slope of the coin's excess return on the age is +0.00013 per day at 5 days (t 0.19, 55 cases, Spearman 0.08) and +0.00029 at 10 days (t 0.18, 27 cases), matching step 5's t of +0.44 on 92 day-pooled cases.
- **F2:** Depth, time since the low and recent return grade nothing either, so neither the brief's claim nor its rivals show here: 10-day slopes on the 60-day drawdown (t -0.10), days since the 20-day low (t -0.37) and the 10-day past return (t 0.14); 5-day excess is +2.2 %, +1.8 % and +1.6 % from the deepest to the shallowest drawdown tercile.
- **F3:** What the market did instead is a hump, not a slope. On the 10-day grid, stretches aged 1-20 days returned -3.0 % excess (11 cases), 21-50 days +10.7 % (t 2.15, 12 cases) and 51-100 days +0.1 % (4 cases).
- **F4:** The hump appears in every age band of the overlapping daily view and in both main coins, but these days overlap and are not independent cases. Across all falling agitated days, 5-day excess is +0.6 % at age 1-10, -1.8 % at 11-20 (40 % up), +6.3 % at 21-30 (74 % up), +5.2 % at 31-40, +0.9 % at 41-50 and -0.6 % at 51-80. Ages 11-20 are negative for both ETH (-6.2 %) and LTC (-3.5 %), and ages 21-40 positive for both (ETH +4.6 %, +9.0 %; LTC +6.4 %, +3.6 %).
- **F5:** Overall, falling agitated days lean slightly up, but the excess cannot be told from zero: +1.86 % excess over 5 days (t 1.41, 55 grid cases), +3.1 % in total. The 10-day excess is positive in 2019, 2020 and 2021 alike (+3.2 %, +2.5 %, +5.1 %). The sample is thin: 276 falling agitated coin-days on only ETH, LTC and XMR in the explore half.
- **F6:** Old stretches lose the rebound, and that is what flattens a linear age forecast. The forecast puts its largest positions on ages past 50 days, whose 5-day excess is -0.6 % (overlapping, 51 days) and 10-day excess +0.1 % (4 grid cases). Those large positions sit beside a total move per case of -0.84 % against a 0.34 % trade cost.

## Ideas
- `103-03.b2.c1_young-stretch-age-rebound` (from F3, F4, F6): In a falling, agitated market, the longer a coin has stayed in that falling, agitated state (close below its 200-day mean and 90-day swing above its past year's median), the larger its rise over the next 5 days, only while the stretch is younger than about six weeks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
