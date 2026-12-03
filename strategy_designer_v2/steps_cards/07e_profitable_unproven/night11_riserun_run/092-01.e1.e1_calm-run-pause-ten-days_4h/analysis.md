---
line: 7.e profitable but not proven
backtest: 092-01.e1.e1_calm-run-pause-ten-days_4h
idea tested: 092-01.e1.e1_calm-run-pause-ten-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4606 USD
---
## Findings
- **F1:** The book's gain is mostly the market's own rise. Of its summed bar gains of 9.08 on the explore half, 5.69 (63 %) is the position held times the coin's mean return, and only 3.39 is timing. On days in a position the book's mean daily return was 0.00184, against 0.00298 for holding the coins (Sharpe 1.57 against 1.30 over 2174 days). It beats holding on Sharpe because it is long only 31 % of the bars, not because its entries are better.
- **F2:** The break bars add nothing over simply being in the rising calm profile. At 60 bars the first-per-cell break cases moved +1.27 % unusual (t 1.05, 197 cases), against +1.23 % (t 0.93, 208 cells) for any bar in the profile, a difference of +0.04 %. At 6 to 120 bars the difference stays between −0.54 % and +0.11 %.
- **F3:** Most of the book's gain is earned after the situation has ended. Only 1.86 of 9.08 comes on bars labelled trending (the break bars). The rest is 4.33 on "unknown" bars and 2.88 on "chop" bars (outside the profile, 14 % of them in a position). The 289 trades, all long, last 24.5 days on average, far beyond the plan's 10.
- **F4:** One bad year and a few trades weigh heavily. In 2018 the book lost (summed bar gain −0.42; its 16 trades averaged −9.1 % with 25 % winners), while the profile's own cells moved −17.5 % unusual at 60 bars. Across all years, the 10 best of the 289 trades carry 834 of the 3267 summed trade percent (26 %).
- **F5:** The run-length effect exists only for long runs, and outside the profile as well as inside it. After runs of 4 or more up bars, the unusual move over 18 bars (3 days) was:
- **F6:** The grade is convex, not linear, and it grows with the horizon. In the rising calm profile at 60 bars, by run length:

## Ideas
- `092-01.e1.e1.e1_long-run-pause-continues` (from F5, F6, F2): When an unusually long unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days. The rise grows faster than the run's bar count: short runs of a few bars are followed by nothing, and each further rising bar adds more than the one before.
- `092-01.e1.e1.e2_calm-long-run-pause-continuation` (from F6, F1, F3): In a rising, calm market, when an unusually long unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next ten days. The rise grows faster than the run's bar count, with nearly all of it following the longest runs.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
