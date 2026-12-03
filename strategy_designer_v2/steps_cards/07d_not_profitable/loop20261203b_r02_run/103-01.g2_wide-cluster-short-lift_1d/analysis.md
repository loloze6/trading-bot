---
line: 7.d confirmed, not profitable
backtest: 103-01.g2_wide-cluster-short-lift_1d
idea tested: 103-01.g2_wide-cluster-short-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5842 USD
---
## Findings
- **F1:** The deepest fall of the book on the days of its regime is −25.9 %, against a yearly return of +25.5 %, and it lies entirely in w18 (212 coin-days, −34.3 % in summed book returns over 90 days); in it BCH lost −34.4 % of book return (48 days, its own summed move −90 %), entered after a falling 20 days (mean 20-day return −8.3 %, close in the lowest 29 % of its 20-day range); XMR lost −6.4 % on a 20-day return near 0.
- **F2:** Without w18 the same book has a Calmar of 3.54 (yearly +62.6 %, deepest fall −17.7 %), so the failed Calmar comes from w18's falls and not from the rest of the record.
- **F3:** On the book's days in a position, the next day's return is −0.09 % when the coin's 20-day return is at or below 0 (130 days) and +0.41 % when it is above 0 (157 days); in w18, BCH lost −17.7 % with its 20-day return negative and XRP and ZEC gained (+2.0 % and +6.3 %) with it positive.
- **F4:** Keeping the book only while the coin's 20-day return is positive cuts the deepest fall from −25.9 % to −14.5 % and raises the yearly return from +25.5 % to +42.0 %, the Calmar from 0.99 to 2.89 and the Sharpe from 0.77 to 1.34, and keeps 55 % of the position days; a 10-day return as the condition does worse (Calmar 0.55), and keeping only forecasts above 10 does too (Calmar 0.44).
- **F5:** The 20-day rise is not an effect of its own. On the 3-day grid in the regime, cases with a positive 20-day return but no widening earn −1.35 % of excess return (33 cases, t −0.77), while those with a widening earn +0.69 % (49). With the 20-day return at or below 0 the figures are −1.55 % without widening (39) and +0.37 % with it (25). The widening is what separates the cases, which fits the theory that a wide spell draws buyers back only when buyers are already present, not while the coin is sliding to the bottom of its range.
- **F6:** The effect is graded and short-lived. Over 3 days the excess return is −1.46 % with no widening (72 cases), −0.66 % for forecasts from 0 to 10 (40) and +2.04 % for forecasts above 10 (34, t 1.97), with an overall slope t of 2.12 (146 cases). Over 6 and 10 days the slope is gone (t 0.02 on 69 cases, −0.22 on 46), so the horizon should stay at 3 days.

## Ideas
- `103-01.g2.d1_wide-cluster-lift-after-gains` (from F1, F2, F3, F4, F5, F6): In a choppy, calm market, while the coin's 20-day return is positive, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
