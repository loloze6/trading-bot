---
line: 7.c no effect
backtest: 097-01_return-swing-widening-precedes-decline_1d
idea tested: 097-01_return-swing-widening-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4283 USD
---
## Findings
- **F1:** In rising calm, at the plan's 5-day horizon, swing growth (the 10-day over the 90-day standard deviation of daily returns, minus 1) does not predict the excess return: slope t -0.31 and Spearman -0.05 on 50 non-overlapping cases, and the widest quintile's excess is only -1.0 % (t -0.42). This matches step 5's unusual move of -0.82 % with t -0.81 over 167 case days.
- **F2:** Over 5 days the market instead kept its rise: the past 10-day return predicts the excess 5-day return positively in rising calm (t +2.10, 50 cases). Coins whose swing had shrunk rose +1.37 % above drift (65 % up), while widened coins were flat in raw terms (-0.08 %).
- **F3:** The idea's gradient appears at longer horizons. Over 10 days in rising calm, swing growth has a slope t of -2.17 (24 cases) and its positive part a slope t of -2.52; excess returns fall steadily across the quintiles, from +2.2 % / +6.8 % / +7.1 % to -5.1 % and -10.1 % (top quintile t -2.40, 20 % up). Over 15 days, cases with a widened swing lie -10.0 % below drift (t -4.05, 8 cases), against +11.5 % for a shrunk swing.
- **F4:** Widening of the downside swing alone (the root mean square of negative daily returns, 10-day against 90-day) predicts the fall more steadily across horizons than total swing growth in rising calm. Its slope t is -1.54 at 5 days, -1.75 at 7, -2.15 at 10 and -2.36 at 15, against -0.31, -0.72, -2.17 and -1.51 for total swing growth.
- **F5:** The 5-day effect is stronger outside rising calm than inside it: slope t -2.74 on 194 cases outside, against -0.31 inside. Rising agitated shows -1.72 at 5 days and -1.68 at 10. This is against the brief's claim that the effect lives in calm markets, but it lies outside this research's box.
- **F6:** All of this rests on few cases: 50 grid cases at 5 days, 24 at 10 and 16 at 15 in the explore half, mostly BTC and ETH (20 and 17 cases at 5 days), all from one year (2020). The 10-day slope is negative on BTC (t -1.44) and near zero on ETH (t -0.15), so the longer-horizon readings in F3 and F4 are fragile.

## Ideas
- `097-01.c1_swing-widening-ten-day-decline` (from F1, F3, F6): In a rising, calm market, the more a coin's 10-day swing (the standard deviation of its daily returns) has grown against its 90-day swing, the more the coin falls over the next 10 days.
- `097-01.c2_downside-swing-widening-decline` (from F3, F4, F6): In a rising, calm market, the more the size of a coin's down days over the last 10 days has grown against their size over the past 90 days, the more the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
