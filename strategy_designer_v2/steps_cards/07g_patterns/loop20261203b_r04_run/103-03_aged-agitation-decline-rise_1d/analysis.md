---
line: 7.g patterns
backtest: 103-03_aged-agitation-decline-rise_1d
idea tested: 103-03_aged-agitation-decline-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3431 USD
---
## Findings
- **F1:** Of the 12 coins, only LTC is in the explore half, and its falling-agitated regime gives just 33 non-overlapping 5-day cases in 4 windows (w10 8, w13 6, w14 8, w17 11), with a mean excess 5-day return of +2.15 % (t 1.18).
- **F2:** The tested forecast, the age of the swing-above-median stretch, does not grade the move on these bars: its slope on the 5-day excess return has t 0.13 (n 33), t 0.19 at 3 days (n 57) and t -0.07 at 10 days (n 16), and its top tercile (+2.4 %) earns less than its bottom tercile (+3.9 %).
- **F3:** The length of the combined falling-agitated run, counted inside each window, has a positive slope at every horizon, but none reaches t 2: t 1.69 at 3 days (n 57), t 1.63 at 5 days (n 33), t 1.67 at 10 days (n 16); these share the same stretches, so they are not independent checks.
- **F4:** For that run length at 5 days, the 25-to-50-day bucket shows +10.1 % (12 cases, std 12.5 %), against +0.5 % for 1 to 10 days (8 cases) and -0.5 % for 10 to 25 days (12 cases); its single case beyond 50 days lost 4.0 %.
- **F5:** Depth does not grade the rebound, matching the brief's claim: the drawdown from the window high has a 5-day slope t of -0.31, and the 20-day return a t of -0.17.
- **F6:** On the regime's days, the book's mean daily return is +0.27 % (t 1.82, 172 days), and its 5 best days carry 79 % of its total gain, so a handful of rebound days hold the result.
- **F7:** No other angle stood out among the 11 bar features, the weekdays and the quintiles of the one-day move: the largest gap is the next day after the largest falls (+1.6 %) against after the largest rises (-0.7 %), on about 35 cases each.

## Ideas
- No ideas: Across about 15 angles on one coin's 33 regime cases, the strongest pattern, the age of the combined falling-agitated stretch, has t near 1.65 (F3, F4), which does not stand out from chance after this many looks. The brief's own idea, the stretch's age rather than the agitation's age, is the follow-up worth testing on all twelve coins, but these bars do not support it as a finding.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
