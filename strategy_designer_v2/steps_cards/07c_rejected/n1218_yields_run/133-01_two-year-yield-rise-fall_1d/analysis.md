---
line: 7.c no effect
backtest: 133-01_two-year-yield-rise-fall_1d
idea tested: 133-01_two-year-yield-rise-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4919 USD
---
## Findings
- **F1:** The tested relation is absent across horizons on the whole sample: the slope of the coin's drift-removed forward return on the forecast has t +0.97 at 5 days (1237 cases, 353 dates), +0.55 at 10 days (613, 174), +0.71 at 20 days (301, 85) and +1.14 at 40 days (145, 40), all on the idea's side but none near 2.
- **F2:** The effect is in agitated markets only: there the slope rises with the horizon, t +0.80 at 10 days (281 cases, 124 dates), +1.94 at 20 days (135, 60) and +3.03 at 40 days (63, 28, slope 0.024 per forecast unit); in calm markets it is t +0.63, −0.62 and +0.02 at the same horizons (216/107/50 cases).
- **F3:** Within agitated markets, both sides point the theory's way: the coin's drift-removed 20-day return is −2.4 % after the 2-year yield rose (71 cases) and +6.4 % after it fell (56 cases). In calm markets both are negative, −6.4 % after rises (55) and −4.5 % after falls (45), so no spread.
- **F4:** On the whole sample the move is not graded with the forecast's size. The mean 20-day return by forecast bin is +0.7 % (≤ −10), −4.4 % (−10 to −5), +16.4 % (−5 to −1), +14.1 % (1 to 5), +0.3 % (5 to 10) and +3.2 % (≥ 10). The slope inside the "yield fell" side alone is even negative at 10 days (t −1.89, 275 cases, 76 dates).
- **F5:** The coin has not priced the yield shift by the day it shows: the coin's own past 20-day return has a slope of −0.0003 on the forecast (t −0.11, 301 cases, 86 dates). Whatever response exists comes later, which is consistent with the slower agitated-market response at 40 days in F2.
- **F6:** The whole-sample sign is unstable across years: the 20-day slope's t is −1.14 in 2017, +0.04 in 2018, +1.18 in 2019, −1.58 in 2020 and +1.45 in 2021. Neither the raw 2-year change (t −0.21 at 20 days), the 10-year change (t +0.55) nor the curve's change (t +0.82) does better than the scaled forecast.
- **F7:** The tested idea's size is +0.38 % per case over 20 days (t 0.21, 145 days, strength 0.007), against a cost of 0.32 % per trade. So a book on it cannot pay whatever the holding or sizing; only a larger move, such as the agitated-market move of F2 and F3, could.

## Ideas
- `133-01.c1_agitated-market-yield-shift-40-days` (from F2, F3, F5, F1, F7): In an agitated market, the more the US 2-year Treasury yield has risen over the past 20 days, measured against its usual 20-day change over the past year, the more the coin falls over the next 40 days (and the more it has fallen unusually, the more the coin rises).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
