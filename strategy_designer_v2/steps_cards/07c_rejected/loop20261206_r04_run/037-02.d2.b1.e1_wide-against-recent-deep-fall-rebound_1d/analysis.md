---
line: 7.c no effect
backtest: 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound_1d
idea tested: 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4187 USD
---
## Findings
- **F1:** The tested one-day horizon is where the effect is weakest. On falling-agitated down days in the explore half, the next-day excess return has a day-clustered slope t of 1.33 on fall × width, 0.80 on the strategy's forecast and 0.47 on width alone (190 cases). The verdict's own slope t is 0.11 (1324 cases, 555 days).
- **F2:** Over the next three days, on the non-overlapping 3-day grid (60 cases), the same falling-agitated down days give clear slopes on the idea's own measures. The excess return has slope t 3.18 on fall × width, 2.68 on width against the past 20 days' mean range, 3.63 on the fall in percent and 2.52 on the strategy's forecast.
- **F3:** The 3-day move after a falling-agitated down day grows with how large and wide it was. Large falls on wide days return +4.70 % above drift over 3 days (42 cases, 69 % positive, t 1.31). Small falls on wide days return −5.24 % (4 cases), and small narrow falls −0.22 % (38 cases).
- **F4:** By the fall's size against the coin's past 20-day swing, 3-day excess returns are −2.38 % for the smallest third (21 cases, t −1.55) and +4.94 % for the largest third (19 cases, t 1.73, 68 % positive). At one day the spread is only +0.65 % against +1.39 %.
- **F5:** The signal fades again by five days: the fall × width slope t is 0.79 and the forecast slope t is 1.21 (51 cases). The two-day horizon is in between, with fall × width t 1.60 and forecast t 2.08 (85 cases).
- **F6:** The one-day rebound after falling-agitated down days points the same way on every coin. Excess returns are BTC +0.77 % (t 1.69), LTC +0.73 % (t 1.35), XRP +1.35 % (t 2.12) and ZEC +2.22 % (t 1.90). By year it is weak in 2019 (+0.05 %, 33 cases) and positive in 2018, 2020 and 2021.
- **F7:** A 3-day move of about 4.7 % on large wide falls is about 16 times the 0.29 % cost of a trade. The one-day total move of +0.50 % per case is only 1.7 times that cost.

## Ideas
- `037-02.d2.b1.e1.c1_wide-deep-fall-three-day-rebound` (from F1, F2, F3, F5, F7): In a falling, agitated market, the larger a coin's one-day fall and the wider that day's high-to-low range against the coin's own daily ranges of the past 20 days, taken together, the larger the rise over the next three days.
- `037-02.d2.b1.e1.c2_wide-down-day-three-day-rebound` (from F2, F3, F4, F7): In a falling, agitated market, the wider a down day's high-to-low range against the coin's own daily ranges of the past 20 days, the larger the rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
