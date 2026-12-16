---
line: 7.g patterns
backtest: 100-01.g1_calm-uptrend-swing-awakening-fade_1d
idea tested: 100-01.g1_calm-uptrend-swing-awakening-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4570 USD
---
## Findings
- **F1:** In rising calm bars, the one-day return in units of the 60-day daily swing grades the next days: the short-direction unusual move rises with the size of the fall, with a slope t of 4.11 over 5 days (159 non-overlapping cases) and 3.35 over 10 days (77 cases), but only 1.32 over 20 days (34 cases); the weeks-long horizon the brief claims is the weakest.
- **F2:** Most of F1's slope comes from the up side; the short side alone is weaker. After the largest one-day rises (top quartile), the coin beat its drift by 5.4 % over 5 days (t -2.05) and 11.2 % over 10 days (t -2.08, short direction). After the largest one-day falls (bottom quartile), it lagged its drift by only 1.5 % over 5 days (t 1.07, total move 0.5 %) and 3.65 % over 10 days (t 1.40, total move 1.9 %).
- **F3:** The tested swing ratio (10-day over 60-day swing) points against the idea: its Spearman with the 20-day short-direction move is +0.305 (t 1.81, 34 cases). The top tercile of the swing ratio gave the short a +2.8 % unusual move and the bottom tercile -10.0 %. This matches step 5's -3.61 % per case (t -0.94, 96 days) and the book's Sharpe of -1.25.
- **F4:** The distance below the 20-day high in usual moves grades the decline at every horizon, with slope t 2.56, 2.57 and 2.60 at 5, 10 and 20 days. Its deepest quartile lagged drift by 3.2 % over 5 days (t 2.85, total move 2.1 %, t 1.83). This is the short side of "nearness to high in a rising market", already held (034-01, 034-01.b1, 035-01.b1), so it is not a discovery.
- **F5:** The distance below the 20-day mean in usual moves also grades the next 5 and 10 days (slope t 3.42 and 3.47). The distance below the 50-day mean does too, more weakly (slope t 2.14 and 2.16). The 50-day reading is unstable: its bottom-tercile 10-day mean is positive at 9 of 10 grid offsets but with t from -0.31 to 2.28, and the coin-by-coin signs disagree (BTC rho -0.128, ADA +0.558). This is the short side of the held "calm rise signed average distance" (058-03.b1.d2.e1, both sides), so it is not a discovery.
- **F6:** Close location in the day's range has no effect, in line with the brief: Spearman with the move is -0.07, +0.11 and +0.22 at 5, 10 and 20 days, all with |t| ≤ 1.54. Volume against its 30-day mean and the 5-day sum of down days were also not graded reliably (|t| ≤ 2.1 across horizons, with signs changing). Weekday 5-day means vary from -4.3 % to +2.7 % on only 28 to 32 cases each.

## Ideas
- `100-01.g1.g1_calm-uptrend-shock-fall-week` (from F1, F2, F6): In a rising, calm market, the larger a coin's one-day fall measured in its own usual daily moves over the past 60 days, the more the coin falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
