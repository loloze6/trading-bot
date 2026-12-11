---
line: 7.e profitable but not proven
backtest: 127-01_early-rise-heavy-volume-continues_1d
idea tested: 127-01_early-rise-heavy-volume-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4332 USD
---
## Findings
- **F1:** On the days of the rising regime the book averaged 16.7 bps a day, and 10.8 bps of that is the market's own rise (the position held times the coin's mean daily return over all windows), so only about 6 bps a day is timing; holding the same coins on the same days earned 54.2 bps a day with a Sharpe of 1.75, against the book's 1.56 on this explore half.
- **F2:** Among heavy-volume days (volume above the prior 30-day mean) in a rising market, the next 5 days depend on the close's distance above its 20-day mean in 20-day swing units, in the opposite way to the tested idea. Bursts closing stretched above the median distance return +5.36 % over the coin's 5-day mean (178 cases, 89 days, t 1.47). Bursts closing near the mean return −1.64 % (68 cases, 44 days). By distance quintile the excess runs from −1.31 % in the nearest quintile to +7.38 % in the most stretched.
- **F3:** The stretched-burst effect is clearest over 3 days, at +4.33 % over the coin's mean (280 cases, 134 days, t 2.35 with the cases of one day taken together), while near-mean bursts return −0.56 % (132 cases). Over 10 days the most stretched quintile returns +12.6 % (53 cases, t 1.90).
- **F4:** The book earns where the test did not look: its in-position 5-day cells return +3.71 % when the close is stretched (271 cases, t 1.43) and −0.76 % when it sits near its mean (189 cases).
- **F5:** The gain follows up-day bursts. A heavy-volume day that closed up returns +7.33 % over 5 days (119 cases, 75 days, t 1.65), against −0.23 % for a heavy-volume day that closed down (127 cases).
- **F6:** The stretched-burst continuation is specific to the rising regime: stretched bursts return +5.04 % over 5 days in rising (160 cases), −0.69 % in choppy (70 cases) and +0.62 % in falling (68 cases).
- **F7:** The pattern holds in both halves of the period and on 8 of 9 coins, with only ATOM negative at −1.3 %. Stretched bursts return +6.4 % in w1–w12 (51 cases) and +5.0 % in w13–w18 (127 cases). DOGE's +39.9 % (10 cases) is an outlier.
- **F8:** The book's profit is concentrated. ETH (2.42) and DOGE (1.38) carry about 56 % of the summed daily returns of 6.89, BCH lost (−0.21), and one window, w16, carries 40.8 bps a day over 1,017 coin-days.

## Ideas
- `127-01.e1_stretched-heavy-volume-continues` (from F2, F3, F4, F5, F6, F7): In a rising market, a day traded on heavier volume than the coin's 30-day average and closing stretched far above its 20-day mean, measured in its 20-day swing, is followed by a further rise over the next 3 days; the further the close stretches above that mean and the heavier the volume, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
