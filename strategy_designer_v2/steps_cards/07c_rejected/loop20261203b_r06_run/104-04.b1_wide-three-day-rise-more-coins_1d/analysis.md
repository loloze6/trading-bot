---
line: 7.c no effect
backtest: 104-04.b1_wide-three-day-rise-more-coins_1d
idea tested: 104-04.b1_wide-three-day-rise-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4078 USD
---
## Findings
- **F1:** The tested effect is absent at every horizon: the plan's Welch t was -0.29 on 344 cases. Re-measured on the explore windows' rising agitated bars that closed above their level of 3 days before, the wider 3-day range shows top minus bottom t 0.44 at 5 days (89 cases, Spearman 0.10) and t -0.34 at 10 days (36 cases). On all rising agitated bars, the wider range shows t -0.17 at 5 days (168 cases) and t -1.22 at 10 days (82 cases), where the wider half's excess was +0.8 % against +7.5 % for the narrower half.
- **F2:** In the same situation, the market rewarded how far the close had travelled over the 3 days, measured against the 20-day average daily range, rather than how wide the range was. Over the next 5 days, its Spearman with the excess return was 0.18 (p 0.018, 168 cases), and the top half against the bottom half was +4.3 % against -0.3 % (Welch t 1.89). Over 10 days it was +9.1 % against -0.8 % (t 1.81, 82 cases), and over 3 days t 1.33 (281 cases).
- **F3:** Rising agitated bars that closed above their level of 3 days before were followed by an excess 5-day return of +5.1 % (89 cases), against -1.5 % for those that closed below (79 cases). Over 10 days the figures were +9.4 % against +0.0 %.
- **F4:** Width adds nothing once direction is known. In a rank regression of the 3-day excess return on both, the 3-day travel has t 0.96 and the range multiple t 1.20, neither reliable. Across the range-multiple quintiles, the 5-day excess is flat: +3.0 %, +2.0 %, +2.0 %, -0.4 %, +3.3 %. The widest quintile is mostly up moves (3-day return +10.0 %), while the fourth quintile is mostly down moves (-3.3 %) and is the weakest.
- **F5:** Signing the range stretch by where the close sits in the 3-day range grades the 5-day excess upward across its quintiles: -0.5 %, -0.2 %, +0.9 %, +6.6 %, +3.3 %. The top half against the bottom half gives t 1.63 (168 cases), and at 3 days the lowest quintile is -0.2 % against +1.6 % to +1.7 % for the top three.
- **F6:** The latest single day's range against its 20-day average leans the other way. Its Spearman with the next 10 days' excess return is -0.19 (82 cases), and -0.05 over 5 days (168 cases).
- **F7:** The data behind this is thin and the width effect is not stable. Only four coins had rising agitated bars in the explore windows (LTC 81, XMR 34, XRP 23, ZEC 30 five-day cases), and all four had a positive mean 5-day excess in the regime (+2.9 %, +2.4 %, +0.0 %, +0.6 %). The range multiple's Spearman swung from -0.06 to +0.23 across coins and from -0.32 to +0.40 across years.

## Ideas
- `104-04.b1.c1_agitated-three-day-travel-continues` (from F2, F3, F4): In a rising, agitated market, the farther a coin's close has risen over the last 3 days, measured against its average daily high-to-low range over the past 20 days, the larger its rise over the next 5 days.
- `104-04.b1.c2_wide-stretch-closed-high` (from F5, F1, F4): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days against its average daily range over the past 20 days, the larger its rise over the next 5 days, only while its close sits in the upper part of that 3-day range, the higher in it the stronger.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
