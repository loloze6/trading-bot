---
line: 7.g patterns
backtest: 064-01.g2.c1.c2_volume-surge-fades-rising-market_1d
idea tested: 064-01.g2.c1.c2_volume-surge-fades-rising-market
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3990 USD
---
## Findings
- **F1:** In the rising agitated regime of the explore half, the 5-day returns after a bar beat the coin's normal drift on average (+0.18 % per grid case, 274 cases on 161 days), and the book's short days lost (mean gain -0.10 % on 572 short coin-days) while its long days gained (+0.17 % on 814). A short side meets a market that keeps rising there.
- **F2:** The 30-day volume change against the 30 days before, the tested idea's own measure, has a negative day-clustered slope on the 5-day excess return in rising agitated (t -1.75, 121 cases, 73 days). This is the idea's direction but under 2, and it flips sign between windows: the correlation is +0.10 in w3 to w11 (48 cases) and -0.35 in w12 to w18 (73 cases). It also flips between coins, from +0.11 on BTC (59 cases) to -0.49 on XMR (18 cases).
- **F3:** The strongest of the 25 angles looked at in rising agitated was recent volatility against the 90-day volatility (t -2.22, 54 cases; its 20/90 variant t -1.95, 34 days). That is one t near 2 among 25 angles, on 54 cases, so it is not distinct from chance. The shorter variants vr_10_60 (t -1.26), vr_5_30 (t -0.14) and vr_10_40 (t +0.72) do not agree with it.
- **F4:** In the top tercile of volatility expansion (vr_10_60) and of range expansion (rr_10_60), a short would have lost on the total move (-1.78 % and -1.92 % per 5-day case, 41 cases each) and roughly broken even on the unusual move (-0.35 % and -0.42 %). These moves are well short of covering the 0.29 % cost of a trade on the short side.
- **F5:** Every other price angle had |t| under 2 in rising agitated: the 1-, 5-, 20- and 60-day returns, distance to the 20- and 60-day highs (best hi20 at t +1.81, which favours longs), close position in the day's range, range size and up streaks. By weekday, means run from -2.7 % (Sunday) to +3.5 % (Thursday) on 33 to 44 cases each, too few to separate from noise. By window, means swing from -9.3 % (w7) to +4.4 % (w5).

## Ideas
- No ideas: I looked at about 25 angles in rising agitated markets on the short side: volume change, volatility and range expansion, returns, distance to highs, streaks, weekday, window and coin. No pattern stands out from chance once that many angles are counted (best |t| 2.22 on 54 cases, inconsistent across variants, windows and coins), and the market there kept rising against shorts (F1, F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
