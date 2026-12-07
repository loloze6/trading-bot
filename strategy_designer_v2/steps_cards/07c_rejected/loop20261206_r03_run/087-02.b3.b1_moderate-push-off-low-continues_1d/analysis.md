---
line: 7.c no effect
backtest: 087-02.b3.b1_moderate-push-off-low-continues_1d
idea tested: 087-02.b3.b1_moderate-push-off-low-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4081 USD
---
## Findings
- **F1:** The tested push shows no graded continuation. On the 3-day grid in rising agitated bars with push > 0, the excess return scaled by the coin's usual move has a slope on push of +0.042 (t 0.66, 349 cases). Over 5 days the slope is -0.064 (t -0.77, 180 cases). The step-5 size agrees: unusual move +0.01 % per case (t 0.02 over 600 days), strength 0.012.
- **F2:** The scaled 3-day and 5-day rises do not grade the next 3 or 5 days either. Slopes on the rise side are z3 +0.013 (t 0.13, 269 cases) and z5 -0.009 (t -0.09, 284 cases) at 3 days, and z3 +0.066 (t 0.54) and z5 -0.024 (t -0.21) at 5 days. The buckets are not monotonic: by z3 the 3-day excess goes +0.30 %, +1.65 %, +4.05 %, +0.83 %, -0.73 % (bins 0–0.5 up to 2–3).
- **F3:** What the market did instead is a hump, not a rise that grows with the push. Only the band of push 1–1.73 swings earned over 3 days: +2.84 % excess (t 2.79, 77 cases). Pushes under 1 swing earned -0.11 % (t -0.15, 124 cases) and +0.14 % (t 0.14, 88 cases), and pushes above 4 swings fell -8.7 % (5 cases).
- **F4:** Even that band rests on 2017 and two coins, so it is not a steady effect. In 2017 it earned +5.65 % excess (t_day 2.48, 25 cases), and on ETH +6.80 % (t 2.64) and BCH +5.31 % (t 2.63). In 2019 it lost -5.24 % (3 cases) and on ATOM -2.02 % (10 cases). Across all positive pushes, 2018 lost -9.6 % over 3 days (t -3.33, 8 cases).
- **F5:** The only graded hint is at a longer horizon. Over the next 10 days, the scaled excess return rises with the 3-day return in swing units: slope +0.31, t 1.88, 145 non-overlapping cases. At 3 days the same slope has t 0.58 (497 cases) and at 5 days t 0.96 (297 cases).
- **F6:** A close at its own 3-day low did not recover more than usual over the next 5 days: excess -1.64 % (t -1.41, 117 cases). This matches the source's claim that dips in this market do not bounce, but it is not a long signal.
- **F7:** Costs leave no room at the tested horizon. The total move per case over 3 days is +0.39 %, against 0.33 % per trade (1.2 times the cost), and the unusual move is 0.0 times the cost. A move only becomes large enough over a longer hold; the 5- and 10-day bins in F3 and F5 reach 2–7 % in their better cells.

## Ideas
- `087-02.b3.b1.c1_short-push-continues-ten-days` (from F5, F2, F7): In a rising, agitated market, a coin's rise over the last 3 days, measured in units of its 30-day daily swing, keeps going over the next 10 days, and the larger that scaled rise, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
