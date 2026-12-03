---
line: 7.g patterns
backtest: 103-01_wide-range-day-rise_1d
idea tested: 103-01_wide-range-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3556 USD
---
## Findings
- **F1:** In rising agitated bars on a non-overlapping 5-day grid (115 cases, ETH, XMR and XRP), the 20-day daily-return swing ranks against the next 5 days' return in excess of the coin's normal drift (Spearman rho -0.227, p 0.018, n 109). On a 10-day grid the link is stronger (rho -0.403, p 0.0025, n 54). It is negative in all three coins at 10 days (ETH -0.168, XMR -0.395, XRP -0.330).
- **F2:** By quartile of the 20-day swing, the next 5 days' excess return falls from +2.99 % (t 2.25, 28 cases, swing 2.1 % to 3.9 % a day) in the calmest quartile to -3.79 % (t -1.32, 27 cases, swing 7.6 % to 15.7 % a day) in the most agitated. The ordering is not stable by window at 5 days (w14 +0.297, w15 -0.127, w16 -0.211, w17 +0.306). It holds in the two larger 10-day windows (w15 -0.329, w16 -0.397) and is flat in w17 (+0.011).
- **F3:** The tested idea's own grading is absent in the bars. The day's range over its 20-day mean ranks at rho 0.049 (p 0.61, n 109) with the next 5 days' excess return, and rho 0.003 at 10 days (n 54). Its widest quartile (1.30 to 3.82 times usual) is followed by -0.95 % against +0.12 % for the narrowest. This agrees with step 5's main slope t of 1.29, the down-close slope of -0.0008 and the size of -1.10 % per case (t -1.36).
- **F4:** Closeness of the close to its 20-day high ranks positively with the next 5 days' excess return (rho 0.220, p 0.022). The top quartile gives +6.59 % (t 1.78) and the bottom -4.36 % (t -1.82). It flips sign in w14 (-0.188) and w17 (-0.129), and at 10 days in w17 (-0.468) and ETH (-0.220). It is also close to the nearness-to-high ideas the map already holds in rising markets. This is not a new finding to act on.
- **F5:** No other angle stands out from chance after about ten variables and the weekday split. The day's return gives rho -0.046, the 5-day return 0.063, the close location in the range -0.107, the volume against its 20-day mean 0.088, and the 20-day swing against the 60-day swing -0.019 at 5 days. No weekday reaches |t| 1.5 (largest Sunday -6.5 %, t -1.42, 20 cases).

## Ideas
- `103-01.g1_quiet-coin-in-agitated-uptrend` (from F1, F2): In a rising, agitated market, the smaller a coin's daily swing over the past 20 days, the larger its rise over the next 10 days above its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
