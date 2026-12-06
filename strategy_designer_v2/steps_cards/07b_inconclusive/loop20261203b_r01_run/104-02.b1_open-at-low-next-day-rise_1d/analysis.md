---
line: 7.b inconclusive
backtest: 104-02.b1_open-at-low-next-day-rise_1d
idea tested: 104-02.b1_open-at-low-next-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3969 USD
---
## Findings
- **F1:** The slope is on the side the idea predicts, and the supporting check is what fails. On in-regime up days the 1-day excess return falls as the open's share of the range rises: slope -0.039, day-clustered t -2.15, 404 cases in the explore half. Step 5 found t -2.18 on 1052 cases. Its allocation-weighted check came out at -0.06 %, while the explore half gives +0.13 %, so the check sits near zero and changes sign between the halves.
- **F2:** The gradient is steady across the data. In 7 of 8 windows with at least 8 cases the slope is negative (0.875). Up days in the lowest share quintile beat the other up days in every year: 2017 +3.48 % vs +2.06 %, 2018 +0.91 % vs -1.92 %, 2019 +1.10 % vs -1.23 %, 2020 +0.13 % vs -0.46 %, 2021 +0.83 % vs -0.36 %. They also do better in 5 of 6 coins; ETH is the exception at +0.04 % vs +0.40 %.
- **F3:** The effect is too small per bucket for this data to show clearly. Next-day excess return by share quintile, from lowest share to highest, is +0.75 % (t 1.03), +0.42 % (t 0.42), 0.00 %, -0.71 % (t -0.97) and -0.97 % (t -1.17), with 81 cases each. Only the two lowest quintiles are above the coin's drift. The average up day is -0.10 %, against +1.01 % after down days, so a book that buys every up day dilutes the strong cases. Step 5 put the size at -0.11 % unusual move per case (t -0.42).
- **F4:** The effect lives at the one-day horizon only. Day-clustered t of the slope is -0.58 at 3 days (145 cases) and +0.80 at 5 days (72 cases).
- **F5:** The pattern is specific to up days, as the brief predicts. On down days the 1-day slope is +0.024 (t +1.27, 358 cases).
- **F6:** Close location carries about as much information as the open's share. With both terms in the 1-day regression, the share's t is -1.88 and the close location's t is -1.98.
- **F7:** The dip measured as a share of price is not graded. Next-day returns by quintile of (open − low)/close run +0.28 %, -0.23 %, +1.73 %, -0.44 % and -1.84 %, so the information sits in the share of the day's range.

## Ideas
- `104-02.b1.b1_open-at-low-next-day-more-coins` (from F1, F2, F3): In a choppy, agitated market, on an up day, the nearer the open sits to the day's low, as a share of that day's high-to-low range, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
