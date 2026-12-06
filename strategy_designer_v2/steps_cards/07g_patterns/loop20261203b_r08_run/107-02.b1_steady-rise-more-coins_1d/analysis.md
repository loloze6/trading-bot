---
line: 7.g patterns
backtest: 107-02.b1_steady-rise-more-coins_1d
idea tested: 107-02.b1_steady-rise-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3793 USD
---
## Findings
- **F1:** Within rising calm, on the 10-day grid (47 cases, 31 days), the coin's 20-day daily volatility was the strongest of 11 measures tried, and it points down: slope −0.082 per standard deviation, day-clustered t −3.31; mean excess 10-day return by tercile was +11.8 % (calmest), −3.0 %, −8.6 % (most agitated).
- **F2:** The low-volatility effect holds on every one of the 10 grid offsets (t −2.35 to −3.99, 16 to 21 days per offset), still holds with the 20-day return as a control (t −2.25 to −4.32), and holds within each coin's own terciles (+8.2 %, +4.9 %, −10.3 %, 280 overlapping cases); with few independent days and 11 measures tried, it is the only measure that is consistent across offsets.
- **F3:** The tested idea's own measures do not carry the effect in the explore half: share of up days t 0.97 (offsets −0.91 to 1.25), raw steadiness t 1.29, forecast t 1.65. This matches step 5's unusual move of +0.10 % per case (t 0.05), against a total move of +1.52 % that is almost all normal drift (+1.42 %).
- **F4:** Nearness to the 20-day high also predicts gains (t 2.60; offsets 1.09 to 3.33), but the map already holds this effect in rising calm (034-01, 035-01.b1), so it is not a discovery.
- **F5:** Short-term volatility against its 60-day level is weaker and mixed: t −0.84 to −2.86 across offsets, within-coin terciles +2.1 %, +1.8 %, −1.3 %, with opposite signs by coin (XRP −22.8 %, LTC +11.9 %), so it is not a finding.
- **F6:** The book's active-day returns by weekday (−0.9 % to +3.8 % on 33 to 39 days each) and by window (w13 −1.45 %/day, w15 +4.58 %/day) show no pattern that stands out from noise.

## Ideas
- `107-02.b1.g1_narrow-swings-calm-rise-continues` (from F1, F2, F3): In a rising, calm market, the smaller a coin's day-to-day swings over the past 20 days, the more the coin rises over the next 10 days. A rise made with narrow daily moves is followed by more gain than one of the same size made with wide ones.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
