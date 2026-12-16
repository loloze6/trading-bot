---
line: 7.e profitable but not proven
backtest: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d
idea tested: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4218 USD
---
## Findings
- **F1:** In rising calm, the book earned 31.29 bps a day over 744 days, against 59.85 bps for holding the same coin-days; its Sharpe was 3.36 against 2.53, and its correlation with holding was 0.74.
- **F2:** Of the book's 31.29 bps a day, 15.39 bps is the market's own rise (position × the coin's mean daily return) and 16.10 bps is timing, so about half the gain is just being long in a rising market.
- **F3:** The timing does not come from the idea's forecast: timing was 10.57 bps a day on the 985 regime coin-days with a forecast above 0, and 10.50 bps on the 135 days with a forecast of 0.
- **F4:** The timing comes from the position size, which is scaled by volatility (vol target, 60 days). Lower-swing coins were held larger (BTC at a mean position of 0.76, against 0.21 to 0.36 for ZEC and ETH), and BTC and ETH carry 2.62 of the 2.81 summed daily book return.
- **F5:** On the regime's non-overlapping grid, a lower raw 20-day daily-return swing is followed by a higher excess return: t −2.59 at 20 days (43 cases), t −2.02 at 40 days (19 cases) and t −1.62 at 10 days (89 cases).
- **F6:** The brief's own quantities predict nothing on the same grid: the 20-day share of up days has t 0.43 (20 days) and 0.60 (10 days), and the 20-day return has t −0.38 (20 days).
- **F7:** The regime alone carries a positive excess: the mean excess return over the coin's drift is +4.25 % at 20 days and +2.86 % at 10 days on the regime's grid cases. Step 5's own size is a total move of +1.90 % per case, of which the unusual move is −1.28 % (t −0.62).
- **F8:** The gain is spread over time and not held by a few trades, though the last year fades: the book made 47.6, 43.8, 26.1 and 27.8 bps a day in 2016, 2017, 2019 and 2020 and −2.6 bps in 2021. Of 194 trades, 70 % won, and the top 10 make 834 of the 2,036 summed net percent.

## Ideas
- `107-02.e2.e2.e1.e2.e1_quiet-days-calm-rise` (from F3, F4, F5, F6): In a rising, calm market, the smaller a coin's day-to-day swing over its last 20 days, the more the coin rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
