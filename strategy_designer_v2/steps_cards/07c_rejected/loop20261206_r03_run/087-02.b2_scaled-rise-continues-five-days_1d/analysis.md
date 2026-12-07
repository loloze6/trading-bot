---
line: 7.c no effect
backtest: 087-02.b2_scaled-rise-continues-five-days_1d
idea tested: 087-02.b2_scaled-rise-continues-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3824 USD
---
## Findings
- **F1:** At the plan's 5-day horizon the push does not carry. On the non-overlapping 5-day grid in rising agitated bars, cases with a positive 3-day push gain only +1.51 % over drift (t 1.21 with same-day cases taken together; 161 cases on 102 days). Weighted by the push, t falls to 0.92. This matches the verdict's size: +0.31 % unusual move against a 0.33 % cost per trade, t 0.40.
- **F2:** The continuation is stronger at 3 days than at 5, but still not proven. On each horizon's own grid, positive-push cases gain +0.38 % over 1 day (t 1.63, 845 cases), +0.62 % over 2 days (t 1.51), +1.19 % over 3 days (t 1.63, 269 cases on 174 days) and +1.51 % over 5 days (t 1.21).
- **F3:** The grading the theory claims appears at 3 days.
- **F4:** Most of the effect comes from one year. In 2017, positive pushes gain +2.90 % over 3 days (90 cases). Without 2017 they gain +0.33 % (t 0.34, 179 cases), and over 5 days +0.61 % (t 0.36). 2018 gives -6.22 % (6 cases) and 2020 gives -0.89 % (43 cases).
- **F5:** The coins split. Over 3 days after a positive push:
- **F6:** What the market does after a 3-day fall in this regime is continuation down, on the next day only. The bottom push quintile (pushes of -4.45 to -1.10 swing units) loses 2.23 % over drift the next day (t -2.54, 62 cases). By 5 days it is back to 0.00 %. This is the short side, which is outside this research's long-only box.

## Ideas
- `087-02.b2.c1_scaled-push-continues-three-days` (from F2, F3, F1, F4, F5): In a rising, agitated market, a coin whose 3-day return is large against its 30-day daily swing keeps rising over the next 3 days, and the larger that scaled 3-day rise, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
