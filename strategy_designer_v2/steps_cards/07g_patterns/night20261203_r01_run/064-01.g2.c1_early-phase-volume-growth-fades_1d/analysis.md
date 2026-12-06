---
line: 7.g patterns
backtest: 064-01.g2.c1_early-phase-volume-growth-fades_1d
idea tested: 064-01.g2.c1_early-phase-volume-growth-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3983 USD
---
## Findings
- **F1:** In rising agitated bars there is no edge on its own. On the 5-day grid (274 cases, 161 days) the coin's 5-day return minus its drift averages +0.02 % (t 0.01, cases summed per day). The short side has no base effect to build on.
- **F2:** The tested signal is unstable. Graded on 30-day against prior 30-day volume growth, it gives t -1.08 at 5 days (121 cases, 73 days) and t -0.20 at 3 days. Its sign flips between the early windows (t +1.11) and the late windows (t -1.72), so neither the brief's "dry-up rises" nor the tested "growth fades" holds steadily.
- **F3:** The best short candidate is continuation after a short-term fall, and it does not clear chance. The lowest tercile of the 5-day return is followed by -2.76 % excess over 5 days (t -1.31, 61 days) and -4.13 % over 10 days (t -1.64, 30 days). The graded 5-day-return measure has t 1.31 (Spearman 0.14, p 0.02). That is below t 2 after about 21 feature-and-horizon combinations, and it reverses on ETH (Spearman -0.16).
- **F4:** Next-day returns by 1-day return quintile are all positive. They run from +0.53 % after the largest falls (mean -7.3 %) to +0.09 % after the largest rises (mean +8.3 %), across about 278 bars per quintile. No size of daily move in this market is followed by a falling day.
- **F5:** The book's short side lost and its long side earned. Short coin-days (179) had a coin next-day mean of +0.05 % and a summed gain of -1.19 %. Long coin-days (175) had a coin mean of +0.37 % and a summed gain of +18.0 %. Flat days had a coin mean of +0.33 %. Shorting in this market fought a positive drift that no tested condition removed.
- **F6:** Splits by calendar and by the strongest long-side features are noise-sized:

## Ideas
- No ideas: I looked at volume growth, short-term returns over 1, 5 and 10 days, volatility, range, close location, distance to the 20-day high, age in the regime, weekday, year, coin and the book's sides. No short-side pattern in rising agitated markets reached t 2 (best t -1.64, after about 21 tests), so none is a finding to build a short idea on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
