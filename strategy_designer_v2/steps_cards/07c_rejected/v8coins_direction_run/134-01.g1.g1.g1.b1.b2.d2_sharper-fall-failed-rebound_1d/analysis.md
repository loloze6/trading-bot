---
line: 7.c no effect
backtest: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d
idea tested: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4473 USD
---
## Findings
- **F1:** The tested grading by fall sharpness is weak. On the backtest's own short cases over 10 days (102 cases, 80 days), the short-signed unusual return by quartile of the forecast's size runs -0.2 %, +3.0 %, +1.2 %, +4.2 %, with slope t 1.59. By quartile of the fall's size in usual daily moves it runs +6.1 %, +1.9 %, +2.1 %, +2.7 %. Only the sharpest quarter of falls stands apart, which fits the plan's slope t of 0.92 on 569 cases.
- **F2:** Depth of the slide grades cleanly where fall sharpness does not. Slide depth here means how far the close two days after the fall sits below the fall day's close, in usual daily moves. On the same 10-day cases, the short-signed unusual return by slide quartile runs +8.3 %, +3.9 %, +2.3 %, -1.7 %, deepest slide first, with about 23 cases each. Round 1's grid of failed rebounds in falling calm repeats the order: +9.1 %, +8.4 %, +6.8 %, -4.5 % (26 cases).
- **F3:** The slide grading also holds over 5 days. By slide quartile the 5-day short-signed unusual return runs +4.0 %, +5.1 %, +1.3 %, +1.2 % (33 cases each). On every falling-calm grid bar over 10 days, the short return falls as the slide shallows: by slide quintile it runs +4.5 %, +4.3 %, +1.8 %, +0.5 %, with slope t 1.20 on 100 cases.
- **F4:** The cases move with the idea more surely at shorter horizons than at the plan's 10 days:
- **F5:** The 10-day result is uneven across periods and coins. By year it was +7.2 % in 2018 (39 cases) and +2.8 % in 2019 (36), but -13.4 % in 2020 (11) and -2.5 % in 2021 (10). By coin it was positive on XMR (+3.5 %, 32 cases) and LTC (+2.4 %, 39), and near zero on XRP (-0.1 %, 25).

## Ideas
- `134-01.g1.g1.g1.b1.b2.d2.c1_deeper-slide-falls-further` (from F2, F3, F1): In a falling calm market, after a one-day fall, the further the coin's close two days later sits below the fall day's close, measured in the coin's usual daily moves, the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b2.d2.c2_deep-slide-week-follow-through` (from F3, F4, F2): In a falling calm market, after a one-day fall, the further the coin's close two days later sits below the fall day's close, measured in the coin's usual daily moves, the larger its fall over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
