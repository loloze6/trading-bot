---
line: 7.g patterns
backtest: 092-01_long-up-run-pause-continues_4h
idea tested: 092-01_long-up-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4502 USD
---
## Findings
- **F1:** Each case's 18-bar move above the coin's drift grows with the run's length: the slope is +0.29 % per extra up bar (t 2.25, day-clustered, 3,259 cases). Runs of 1–2 bars average −0.31 % and runs of 4 or more average +0.84 % (t 1.82, 382 days). Runs of 1 and 2 bars alone give −0.61 % (t −1.60, 551 days) and −0.66 % (t −1.29, 481 days). The idea's main measure fails because about two thirds of its cases are short runs that do slightly worse than drift. It does not fail because the length grading is absent.
- **F2:** The length grading lives in falling markets, where the 60-day return is below −10 %. There the slope is +0.84 % per up bar (t 2.48, 628 cases), runs of 4+ bars add +2.55 % (t 2.05, 64 days) and runs of 1–2 bars lose −1.29 %. In choppy markets the slope is −0.17 % (t −0.39). In rising markets it is +0.40 % (t 1.61). The grading fades at 6 bars (falling, t 0.60) and at 36 bars (falling, t 0.12).
- **F3:** The tested book earns from the coins' drift, not from timing. Its Sharpe of 1.309 beats holding by only 0.019, it is in a position on 99 % of coin-days, and its per-case total move of +0.64 % is almost all normal drift (+0.73 %).
- **F4:** The run-end cases change sign by year, so the effect is not stable over time. They average +1.78 % in 2017 (t 2.10), −1.84 % in 2018 (t −2.33) and −1.24 % in 2019 (t −2.34). Down-run ends follow the same pattern (2017 +2.30 %, 2018 −1.84 %).
- **F5:** The 4-hour bar opening at 16:00 UTC rises +0.14 % on average (t 5.04, 6,695 bars). It beats the other bars in every year from 2016 to 2021, by +0.07 % to +0.18 %. That is below the 0.24 % cost of one trade, and nothing I measured grades it.
- **F6:** After the lowest decile of 4-hour returns, the next bar rises +0.21 % (t 3.77). That reversal is gone over a day: the lowest volatility-scaled decile gives +0.16 % excess over 6 bars (t 0.38). It is also below the cost of a trade.

## Ideas
- `092-01.g1_falling-market-long-run-continuation` (from F1, F2): In a falling market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises over the next three days, and the more rising bars the run lasted, the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
