---
line: 7.g patterns
backtest: 098-02_close-stretch-above-low-fade_1d
idea tested: 098-02_close-stretch-above-low-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3829 USD
---
## Findings
- **F1:** In choppy calm days (487 coin-days on BTC, LTC, XMR and ADA in the explore windows), where the coin closes within its day's range does not grade the next day: the rank t is -1.08, and next-day excess returns by fifth run -53, +17, -42, -16 and -141 bps, with no steady trend from low to high closes; over 3 days on 164 non-overlapping cases the t is +0.18. This agrees with step 5's slope t of -0.46.
- **F2:** Choppy calm days fall more than the coin's normal drift on average, whatever the close: -47 bps on the next day (t -2.03, 487 days), -114 bps over 3 days (t -1.74, 164 cases) and -243 bps over 5 days (t -2.31, 97 cases). Raw returns are -19, -37 and -112 bps, and about half the days are down (49 %, 48 %, 49 %), so a few large falls carry the mean. This is an ungraded condition, not a graded situation.
- **F3:** None of eight other graded situations orders the next day or the next 3 days inside choppy calm:
- **F4:** Distance from the 50- and 100-day means, the 60-day return, the 60-day drawdown and days since entering the regime do not grade the fall either (t from -0.44 to +0.92; quintiles non-monotonic). So the extra fall in F2 has no graded handle that a short could scale with.
- **F5:** Weekday is a single outlier among the seven tested. Thursday shows -126 bps of next-day excess return (t -2.73, 70 days). The other six weekdays have |t| ≤ 1.61. Against the roughly 40 angles examined, a t of 2.7 on one of seven buckets does not stand out from chance.
- **F6:** The book's in-regime gain per coin in the explore half is small and spread across coins: ADA +104 bps (22 days), BTC +17 (143), XMR +12 (113), LTC +2 (209). The full book still has a Sharpe of -0.68. Against a trade cost of 0.34 %, the idea's measured size is -0.05 % per case, about -0.1 times the cost: there is no graded move to capture.

## Ideas
- No ideas: I examined close location, short- and long-horizon returns, range expansion, 20-day range position, volume, up runs, distances from the moving averages, drawdown, regime age, weekday and coin, at 1, 3 and 5 days inside choppy calm. Only an ungraded extra fall in the regime itself (F2, t about -2) and one weekday bucket (F5) show up, and neither stands out given how many angles were examined or gives a graded situation for a short idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
