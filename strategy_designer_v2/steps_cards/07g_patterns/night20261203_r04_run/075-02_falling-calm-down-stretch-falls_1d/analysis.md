---
line: 7.g patterns
backtest: 075-02_falling-calm-down-stretch-falls_1d
idea tested: 075-02_falling-calm-down-stretch-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4565 USD
---
## Findings
- **F1:** In falling calm bars (936 bars), the tested stretch does not grade the next 10 days. The Spearman rho of stretch against the signed short unusual move is -0.095 (p 0.41, 77 cases). The deepest-stretch quintile (-6.4 to -2.7 usual moves) averages +3.1 % short with t 0.96. The middle quintile averages -2.2 % short, and the above-average quintile averages +2.6 % short (t 0.75).
- **F2:** The idea is far too small for its cost and is not sure. Its unusual move is +0.14 % per case (t 0.13, 188 days, strength 0.020) against a trade cost of 0.32 %. The book's Sharpe is -0.22, and its yearly return is -18.0 % over 4.79 years.
- **F3:** The 10-day short move depends on the window, not the stretch. Windows w8, w9 and w12 average +6.5 %, +7.4 % and +6.5 % short (18, 22 and 19 cases). Windows w13, w14 and w18 average -9.8 %, -8.5 % and -7.9 % (12, 6 and 6 cases).
- **F4:** The strongest pattern found is the 2-day move scaled by the 20-day swing against the next 5 days, at grid offset 0. Its rho is -0.257 (p 0.0012, 156 cases), and the largest 2-day falls are followed by +5.5 % short (t 3.16, 39 cases). The same test on the 1-day move (rho -0.168, p 0.036) disappears on the other four grid offsets (rho -0.002, -0.003, +0.011, -0.094). So the short-horizon carry is a product of where the grid starts, not a market pattern.
- **F5:** The 1-day carry at 5 days is not stable across years. By year, rho is +0.48 in 2016 (11 cases), -0.11 in 2018 (73), -0.35 in 2019 (40), 0.00 in 2020 (18) and -0.06 in 2021 (14). Across coins, it rests mainly on XMR (rho -0.54, 19 cases).
- **F6:** None of the other angles separated the 10-day short move at p below 0.1 (about 35 tests in all). These were the 5-, 20- and 60-day returns, the volatility ratio, the position in the 20-day range, where the close sits in the day's range, relative volume, the day's range and the weekday. The best single bucket was relative volume 1.0 to 1.4 times at +7.7 % (t 2.06, 15 cases), with no grading on either side of it.
- **F7:** The book's daily results are its short exposure to the coin and nothing more. On its worst decile of days the book loses 7.1 % while the coins rise 7.3 %; on its best decile it gains 7.0 % while they fall 7.4 %. The previous day's coin return does not differ between those deciles (-2.1 % vs +0.2 %, with no ordering in between).

## Ideas
- No ideas: Across about 35 angles on falling calm bars, nothing stands out from chance. The stretch does not grade the 10-day move, the only strong short-horizon pattern (the scaled 2-day fall) does not survive a shift of the grid's starting bar, and the remaining differences change sign across windows and years.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
