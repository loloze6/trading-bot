---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4126 USD
---
## Findings
- **F1:** In the explore half, on the plan's 10-day grid, the strategy's own forecast barely predicts the 10-day move beyond drift in rising calm bars: the slope's t is 1.17 (94 cases). It stays weakly positive on every other grid offset (t 1.43 to 2.14), so the full test's t of 0.75 on 287 cases means the effect is weaker still in the check half.
- **F2:** Only the strongest weeks carry the effect. Sorted by the 5-day rise into quintiles of 17 cases each, the 10-day excess return is -4.0 %, +0.2 %, +2.3 %, +0.4 % and +10.6 %. Sorted by the forecast into quintiles, it is not monotonic: -3.1 %, +3.4 %, -3.4 %, +6.8 % and +3.7 %.
- **F3:** The idea's long side, after a rising week, carries what effect there is. After a positive 5-day return the 10-day excess is +3.8 % (45 cases), with a slope on the size of the rise of t 2.06. After a falling week the 10-day excess is -0.2 % (40 cases), so the falling side adds nothing beyond its lowest quintile.
- **F4:** The raw 5-day rise does better than the standardised forecast, but the gain is fragile. On the 10-day grid its slope t is 2.24 at offset 0 and 0.20 to 1.72 at the other offsets (85 cases each). On a 5-day horizon its slope is positive at all five offsets (t 0.24 to 2.82).
- **F5:** The effect is concentrated in rising calm bars. Outside them, the 5-day rise against the 10-day excess has a slope t of 1.14 (423 cases); inside them, 2.24 (85 cases). By year it appears in 2020 (t 2.08, 44 cases) and not in 2021 (t 0.26, 21 cases).
- **F6:** The brief's own situation, a one-day move large for the coin's swing, shows continuation only in its largest rises. On the 5-day grid, by swing-scaled one-day move quintile, the 5-day excess is -1.0 %, -1.0 %, +1.7 %, -1.5 % and +6.4 % (33 cases each). The slope on one-day rises only is t 2.28 (95 cases), but the raw one-day slope is not stable across grid offsets (t -1.59 to 2.69).
- **F7:** In rising calm bars the coins rise above their normal drift whatever the past week did. The mean excess is +1.1 % over 5 days (188 cases), +1.5 % over 10 days (94) and +3.0 % over 20 days (48). The book's Sharpe of 1.016 is therefore mostly holding (Sharpe minus holding's: -0.046), not timing.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e1.e1.c1_calm-rise-up-week-continuation` (from F2, F3, F4, F5): In a rising, calm market, after a rising week, the larger a coin's rise over the last 5 days, the more the coin rises over the next 10 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e1.e1.e1.e1.c2_calm-swing-scaled-day-continuation` (from F6, F5): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing, the more the coin rises over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
