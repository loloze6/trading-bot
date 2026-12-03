---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3817 USD
---
## Findings
- **F1:** Measured with the raw swing-scaled 5-day rise (the 5-day return over the 20-day daily swing times √5), not the plan's forecast standardised against its own past 60 values, the slope on the next 10 days' unusual return in rising calm bars is positive at every grid offset: t 1.62 on the plan's own grid (78 cases), and over the 10 offsets a mean t of 1.83 (min 1.00, max 2.68), slope +0.047 per swing. The plan's standardised, clipped forecast gave only t 0.557.
- **F2:** The continuation sits in the strongest rises, and the move stays convex. On the 10-day grid the top z5 quintile (mean z5 1.70) is followed by an unusual +10.97 % (t 1.77, 16 cases), while the other four quintiles range from -2.4 % to +2.2 %. Over all offsets the top quintile averages +9.8 % against -0.1 % for the rest.
- **F3:** At 5 days the same signal is surer. The slope t on the 5-day grid averages 1.77 over the 5 offsets (min 1.31, max 2.56). Restricted to rising weeks (z5 > 0), the slope's t averages 2.15 (about 89 cases per offset). The top quintile is followed by +5.8 % unusual against -0.3 % for the rest, and on offset 0 the top quintile is +6.26 % (t 2.11, 32 cases).
- **F4:** The effect is not evenly spread. Weeks above one swing are followed, over 10 days, by more than the other weeks on BTC (+3.3 % vs +0.7 %, 72 cases), ETH (+7.3 % vs -2.1 %, 38), XMR (+5.8 % vs -2.7 %, 23) and XRP (+59 % vs +1.8 %, 13), but not on ZEC (+2.6 % vs +6.5 %, 20). By year, 2020 carries most of it (+12.9 % vs +1.8 %, 118 strong cases) and 2021 does not (-3.3 % vs -2.3 %, 16).
- **F5:** The brief's single large day does not continue at short range in rising calm. The one-day swing-scaled move has a slope t of -0.46 at 1 day and -1.69 at 3 days, and over the 10-day offsets its t averages only 0.80. What continues is a week-long rise, not a one-day move.
- **F6:** The total move pays the cost but the unusual move barely does. The mean unusual move on rising calm grid bars grows with the horizon (+0.3 % at 3 days, +1.4 % at 5, +2.2 % at 10, +3.8 % at 20). This matches the verdict's size: +0.20 % unusual and +1.83 % total per case against a 0.29 % trade cost. The book's profit comes mostly from the calm uptrend's drift.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.c1_calm-strong-week-continues-5d` (from F3, F2, F1): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swings, the more the coin rises over the next 5 days beyond its normal drift, the strongest rises carrying most of the move.
- `063-01.d2.e1.e1.e1.e1.e1.c2_calm-strongest-weeks-continue-convexly` (from F2, F1, F4): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swings, the more the coin rises over the next 10 days beyond its normal drift, the move growing faster than the rise for the weeks that rose most against their swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
