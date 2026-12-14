---
line: 7.g patterns
backtest: 056-01_choppy-agitation-depth-fall_1d
idea tested: 056-01_choppy-agitation-depth-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3749 USD
---
## Findings
- **F1:** In choppy agitated bars the coins did not do worse than usual: the excess return over their normal drift was +0.88 % over 5 days (t 0.67, 119 cases), +0.18 % over 10 days (t 0.08, 61 cases) and +5.45 % over 20 days (t 0.83, 28 cases), so the brief's general weakness is not in these windows.
- **F2:** Splitting the choppy agitated cases by their past 20-day move points the brief's way but cannot be told from chance. Coins down over 20 days had an excess of -1.31 % over 5 days (t -0.56, 60 cases on 44 days) and -1.30 % over 10 days (t -0.32, 30 cases on 24 days). Coins up over 20 days had +3.96 % (t 1.71, 43 days) and +2.71 % (t 1.06, 21 days). Over 20 days the sign reversed, with the down coins at +9.59 % (t 0.77, 12 days).
- **F3:** A graded version is also flat: the slope of the excess return on the 20-day move scaled by swing has a t of 0.79 over 5 days (81 days), 0.53 over 10 days (42 days) and -0.46 over 20 days (19 days).
- **F4:** The tested book lost more where the brief says shorts should earn most. On coin-days in a position, the gain before costs was -38.6 bps a day in coins down over 20 days (152 coin-days), against -6.7 bps in coins up over 20 days (215 coin-days). The down coins rose against the short.
- **F5:** No other angle stood out among the 24 rank correlations tried in the regime (8 features at 3 horizons). The only one with p under 0.05 was the 20-day move against the 10-day excess (rho 0.30, p 0.024, 56 cases), and it is not reliable after that many looks. The 5-day returns after the five quintiles of the day's swing-scaled move all stayed between +1.4 % and +4.3 % (about 105 cases each) and were not drift-adjusted. The 10-day weakness of down coins changed sign across years (+30.4 % in 2017, -5.6 % in 2021) and coins (+5.2 % LTC, -6.2 % ZEC).

## Ideas
- No ideas: In choppy agitated markets, no pattern for a short position stands out from chance. I looked at the regime's excess returns at 5, 10 and 20 days, the past 5-, 20- and 40-day moves, the swing ratios, the distance from the 20-day high, the day's range and close position, the swing-scaled daily moves, years, coins, weekdays and the book's gains by past move. The brief's down-coin weakness has a t between -0.3 and -0.6 on 24 to 44 days, and the tested book lost most exactly where the theory says it should earn.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
