---
line: 7.c no effect
backtest: 133-02_two-year-yield-fall-rise_1d
idea tested: 133-02_two-year-yield-fall-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3627 USD
---
## Findings
- **F1:** At the plan's 20-day horizon the effect is absent, with the date-level slope of 20-day excess return on the forecast at t 0.49 over 85 independent dates in the explore windows (t 0.67 over 165 in the full test), and the quintiles do not line up: the strongest-fall quintile returns −0.8 % excess, the strongest-rise quintile −4.3 % and the middle quintile +11.6 %.
- **F2:** Over 3 days the same forecast points the idea's way, with a date-level slope t of 1.78 over 592 dates; long cases (yield fell) average +0.63 % excess against −0.61 % for short cases (Welch t 2.76, 923 against 992 coin-cases); at the date level the long side averages +0.75 % and the short side −0.64 %, about twice the 0.32 % cost of a trade.
- **F3:** The signal fades as the horizon lengthens, with date-level slope t of 1.78 at 3 days, 0.96 at 5 days, 0.62 at 10 days, 0.49 at 20 days, 0.40 at 40 days and −0.14 at 60 days, so whatever the yield shift moves comes within days, not weeks.
- **F4:** The 3-day effect is concentrated in agitated markets (slope t 2.30 over 418 dates, against 1.75 in calm over 298 and 0.36 where the agitation is unknown over 244) and in rising markets (t 2.20 over 382 dates, against 1.24 falling and 0.62 choppy).
- **F5:** The 3-day effect is not stable across years: t 3.07 in 2019, 1.54 in 2021 and 1.01 in 2018, but −0.27 in 2017 and −0.75 in 2020.
- **F6:** Only the yield fall scaled by its usual size carries the effect. The raw fall in percentage points goes slightly the other way at every lookback and horizon tested: t −1.38 for a 5-day fall over the next 5 days, −1.57 for a 5-day fall over the next 20 days, and between −0.24 and −1.37 everywhere else at the 1- to 10-day horizons.
- **F7:** The coin has not priced the shift in at the time of the signal: its past 20-day return does not move with the forecast (slope t −0.01 over 71 dates). The daily coin return shows no reliable response to the daily yield change on the day or with a lag of 1 to 5 days (all |t| ≤ 1.26 over about 840 days).

## Ideas
- `133-02.c1_two-year-yield-fall-3-day` (from F2, F3, F7): The more the US 2-year Treasury yield has fallen over the past 20 days, measured against its usual 20-day change over the past year, the more the coin rises over the next 3 days.
- `133-02.c2_agitated-yield-fall-3-day` (from F2, F4): In an agitated market, the more the US 2-year Treasury yield has fallen over the past 20 days, measured against its usual 20-day change over the past year, the more the coin rises over the next 3 days.
- `133-02.c3_rising-market-yield-fall-3-day` (from F2, F4): In a rising market, the more the US 2-year Treasury yield has fallen over the past 20 days, measured against its usual 20-day change over the past year, the more the coin rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
