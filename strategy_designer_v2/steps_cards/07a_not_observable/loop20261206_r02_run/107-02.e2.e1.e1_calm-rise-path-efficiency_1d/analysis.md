---
line: 7.a not observable
backtest: 107-02.e2.e1.e1_calm-rise-path-efficiency_1d
idea tested: 107-02.e2.e1.e1_calm-rise-path-efficiency
step 5: not observable
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.4802 USD
---
## Findings
- **F1:** The test missed the plan's minimum by only 2: it found 98 distinct grid days with forecast > 0 against the 100 required, from 170 coin-day cases. In the explore half (w1 to w18) there are 88 grid cases.
- **F2:** The situation is rare by construction: rising calm covers 14.2 % of all bars, and the forecast is positive on only 60.8 % of those (874 bars), because the 10-day-return veto removes the rest.
- **F3:** Only 8 of the 12 tested coins produced any bars in the explore half (CRV, FIL, LDO and GRT have none, and ALGO has 1 window). BTC (34) and ETH (28) supply 62 of the 88 grid cases (70 %), while ALGO, DOGE and BCH supply 2, 1 and 4 because they ran in only 1, 2 and 9 windows.
- **F4:** Several windows have almost no rising calm: w5, w9 and w12 have 0 such bars and w8 and w16 have 2, giving 0 to 1 cases each. By year, 2017 gives 6 grid cases and 2018 gives 3, against 22 in 2016 and 31 in 2020.
- **F5:** The outcome varies far more than the effect: the excess 10-bar return per case has a standard deviation of 20.2 % against a mean of +0.76 % (median −1.3 %). The measured strength is 0.078 with t 0.96 on 189 days, so a t of 2 at this strength needs on the order of 600 or more cases. The plan's 100-day floor is a minimum, not enough.

## Ideas
- `107-02.e2.e1.e1.a1_path-efficiency-all-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
