---
line: 7.c no effect
backtest: 107-02.e2.e1.e1.e2_straight-climb-week-continuation_1d
idea tested: 107-02.e2.e1.e1.e2_straight-climb-week-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4292 USD
---
## Findings
- **F1:** The tested forecast found nothing: slope t +0.64 over 345 grid cases, unusual move +0.70 % per 5 days with t 0.83. The raw 10-day straightness does show something on the same rising-calm bars. On 5-day non-overlapping cases its slope t is 2.22 (128 climbing cases), with the top fifth at +6.4 % excess against −1.7 % for the bottom fifth. Over all 201 cases it is 2.09, day-clustered and winsorised, rising to 2.63 without 2017 but falling to 1.61 without XRP. So the standardised, squared forecast hid part of a weak raw signal rather than the market showing the opposite.
- **F2:** The brief's own signal, the share of up days, adds nothing and leans the wrong way. Over 20 days its 5-day clustered t is 0.57 (Spearman −0.017, 201 cases). Holding the volatility-scaled 20-day rise fixed, its t is −1.13 at 5 days, −0.77 at 10 days and −0.71 at 20 days. The rise's t is +2.66 at 5 days and +2.28 at 10 days. This meets the brief's third way of being wrong: steadiness adds nothing once the size of the rise is equal.
- **F3:** What does carry forward is the size of the 20-day rise measured against the coin's own daily swing (z20). Its 5-day clustered t is 1.97 (201 cases, 130 days) and its 10-day t is 1.95 (98 cases); mean excess rises from −2.1 % in the bottom fifth to +5.1 % in the top fifth. A raw 20-day return without the swing scaling gives only t 0.84 at 5 days and 1.22 at 10 days.
- **F4:** The continuation is carried by a tail of large gains, not by a typical case. In every z20 fifth the 5-day median excess is negative (−1.5 % to −0.6 %), and only 44–48 % of cases end above the drift. XRP's top tercile alone has a median of +42.6 %; dropping XRP cuts the z20 t to 1.72 at 5 days and 1.58 at 10 days.
- **F5:** The effect does not hold year by year. 2019's top z20 tercile has a median of −3.6 % and 2021's −0.5 %. Raw straightness's top tercile averaged −7.9 % in 2019 and −3.2 % in 2021, against +8.6 % in 2020.
- **F6:** Across horizons, raw straightness's slope t is 1.55 at 1 day, 1.30 at 3 days, 2.22 at 5 days, 2.66 at 10 days (63 cases) and 1.95 at 20 days (23 cases). Any edge sits at about one to two weeks, not one day.

## Ideas
- `107-02.e2.e1.e1.e2.c1_swing-scaled-climb-continues` (from F2, F3, F4, F6): In a rising, calm market, the larger a coin's 20-day rise measured in units of its own recent daily swing, the more the coin rises over the next 10 days.
- `107-02.e2.e1.e1.e2.c2_straight-climb-two-weeks` (from F1, F5, F6): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
