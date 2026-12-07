---
line: 7.c no effect
backtest: 107-02.e2.e2_quietest-calm-uptrend-rises_1d
idea tested: 107-02.e2.e2_quietest-calm-uptrend-rises
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5592 USD
---
## Findings
- **F1:** Inside rising calm, a lower raw swing (std of daily returns) over the last 20 days is followed by a larger 20-day rise above drift: slope -7.48 with t -3.62 (41 cases, 26 days), and -2.95 with t -2.75 at 10 days (85 cases, 51 days). The tested measure, the swing against the coin's own recent history (sw20rel), shows nothing (t -0.70 at 20 days, -0.72 at 10 days).
- **F2:** The effect holds within each coin. The 20-day swing divided by the coin's own mean swing in the regime has slope -0.354, with day-clustered t -2.79 at 20 days (41 cases, 26 days). Its terciles give +16.4 %, +0.3 % and -11.8 % above drift at 20 days (14, 13 and 14 cases) and +5.6 %, +1.9 % and -4.5 % at 10 days (28, 28 and 29 cases).
- **F3:** The swing effect holds for every lookback from 10 to 60 days: the coin-relative slopes have t from -2.56 to -2.84 at 10 days and from -2.67 to -3.72 at 20 days. At 10 days it is negative in ETH (t -2.64), BTC (t -1.70) and ZEC (t -0.63), and in every year with cases (2016, 2019, 2020, 2021; t -0.38 to -1.63).
- **F4:** The brief's own footprint adds nothing:
- **F5:** The tested forecast (60-day swing against its past-year average) has slope t +0.22 over 129 cases, with an unusual move of -1.99 % (t -0.72). The book's +1.43 % total move per case comes from the coin's +3.42 % normal drift, not from timing.
- **F6:** The rising-calm grid cases are concentrated in BTC (424 regime bars) and ETH (354). BCH and LTC have only 2 cases each at 20 days, so the evidence rests mainly on BTC and ETH (20 and 18 cases at 20 days).

## Ideas
- `107-02.e2.e2.c1_quiet-weeks-calm-uptrend-rise` (from F1, F2, F3, F5): In a rising, calm market, the lower a coin's swing in daily returns over its last 20 days, compared with its usual swing in such markets, the more the coin rises over the next 20 days.
- `107-02.e2.e2.c2_quiet-fortnight-short-rise` (from F1, F3, F4): In a rising, calm market, the lower a coin's swing in daily returns over its last 10 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
