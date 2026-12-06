---
line: 7.g patterns
backtest: 100-02_recovered-fall-weeks-decline_1d
idea tested: 100-02_recovered-fall-weeks-decline
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4362 USD
---
## Findings
- **F1:** In rising calm markets, one-day falls of at least 2 usual moves are rare: 17 of 933 rising-calm coin-days have z ≤ −2 and 42 have z ≤ −1.5. That explains why the tested rule, which also required a close in the upper half, left only 5 cases on 4 days.
- **F2:** Over all rising-calm grid cases, the coin rises more than its normal drift, so a short loses before any signal. The mean short-direction unusual move is −1.10 % over 5 days (181 cases), −1.42 % over 10 days (90 cases) and −4.11 % over 20 days (45 cases). It is negative in every year with more than one case (2016, 2019, 2020, 2021).
- **F3:** Graded over all rising-calm days, a larger one-day fall in usual moves is followed by a larger short-direction unusual move over the next 5 days. The slope is −1.67 % per usual move of the day's return (t −2.36, 146 cases).
- **F4:** That one-day link fades with the horizon: its t is −1.22 over 10 days (72 cases) and −0.15 over 20 days (33 cases). The day's fall size says little about the weeks after it.
- **F5:** Close location on the day predicts nothing over 5 days (t −0.48, 181 cases). Over 10 and 20 days the slope is positive but not significant (t 1.22, 1.24), so a higher close leans toward more decline if anything.
- **F6:** Distance below the 20-day high, in usual moves, predicts the short-direction move. The deeper below the high, the larger the decline: t −2.96 over 10 days (72 cases) and −2.55 over 20 days (33 cases). On the raw 10-day measure, the deepest quartile (−33 % to −10 % below the high) is the only one with a positive mean, +4.0 % (20 cases). The other three quartiles range from −1.5 % to −4.5 %.
- **F7:** A higher 30-day usual daily move goes with a larger short-direction unusual move. Raw, the 10-day slope has t 2.40 (72 cases) and the 20-day slope has t 2.77 (33 cases). Taking each coin against its own level, the 10-day slope has t 3.69 and is positive in each half of the windows (w1–w12 t 2.28, w13–w18 t 3.79) and in all four coins with enough cases (BTC t 1.69, ETH 2.39, XMR 7.87, ZEC 0.59).
- **F8:** F7's slope comes mostly from the lowest-volatility tercile, where the coin rises far beyond drift: −8.5 % short-direction over 10 days (24 cases). The highest tercile has a short-direction move of only +2.5 % (t 0.91, 19 days). So high volatility is more a reason not to stay long than a strong short on its own. Measured against the coin's own 180-day median volatility, the slope is only t 1.44 (24 cases).

## Ideas
- `100-02.g1_calm-uptrend-fall-short-week` (from F3, F4, F5, F1): In a rising, calm market, the larger a coin's one-day fall measured in its 30-day usual daily moves, the larger its decline over the next 5 days.
- `100-02.g2_calm-uptrend-deep-pullback-continues` (from F6, F2): In a rising, calm market, the further a coin's close sits below its 20-day highest close, measured in its usual daily moves, the larger its decline over the next 10 days.
- `100-02.g3_calm-uptrend-volatility-rise-fades` (from F7, F8): In a rising, calm market, the higher a coin's 30-day usual daily move stands above its own past year's median, the larger its decline over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
