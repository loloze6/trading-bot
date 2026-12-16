---
line: 7.c no effect
backtest: 129-01.b1.b1_thin-small-up-day-fades_1d
idea tested: 129-01.b1.b1_thin-small-up-day-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4279 USD
---
## Findings
- **F1:** The fade is real but only in the lightest-volume up days. In rising calm markets, the lightest third of up days by log volume against the 30-day average fell against drift: -0.98 % over 2 days (t -2.01, 87 days), -1.51 % over 3 days (t -2.27, 67 days) and -2.23 % over 5 days (t -2.16, 41 days). The middle third rose (+0.62 %, +0.58 %, +2.27 % over the same horizons) and so did the heaviest third (+1.14 %, +0.24 %, +2.87 %).
- **F2:** The plan's situation (any up day with volume below its 30-day average) mixes the faders with up days that do not fade, so the effect averages away. All such thin up days moved +0.20 % over 5 days against drift (t -0.32, 100 days), and the plan's own main measure was +0.45 % short-direction (t 0.97, 317 case-days).
- **F3:** The effect is graded by volume, as the brief says. Among up days, a lighter day's log volume ratio goes with a weaker next 5 days (Spearman 0.119, p 0.013; day-pooled slope t 1.32 at 5 days). The thinnest quintile (mean log ratio -0.98) fell -1.82 % over 3 days (t -2.14, 58 days). The heaviest quintile (+0.84) rose +3.83 % over 5 days and +7.19 % over 10 days (t 1.42 and 1.50).
- **F4:** The size of the rise adds nothing, so the plan's "smaller rise" half of the forecast diluted the signal. Thin up days by rise-size quartile, 5 days: -0.76 %, -1.47 %, +1.27 %, +1.21 %, all with |t| ≤ 1.37. Thin-and-small up days fell -1.50 % over 5 days (t -1.83) but only -0.42 % over 3 days (t -0.56), much less than the volume-only lightest third.
- **F5:** The fade holds in the later half of the explore windows, where most cases are. In w10–w18 the lightest third fell -1.92 % over 3 days (t -2.39, 54 days) and -2.59 % over 5 days (t -1.97, 32 days). In w1–w9 there are only 9 to 17 cases, with mixed signs.
- **F6:** The fade is stronger on some coins than others. Over 5 days, thin up days fell on ADA (-6.24 %, t -3.21, 8 days) and XRP (-3.46 %, t -2.97, 16 days), and also on TRX (-1.79 %) and in 2021 (-2.41 %, t -1.86). They rose on ZEC (+5.44 %), XMR (+1.13 %) and BTC (+0.75 %).
- **F7:** The lightest third's 3-day fall of 1.51 % (F1) is about 5 times the 0.30 % a trade costs. The tested book's total move of -0.27 % per case could not cover that cost (Sharpe -0.99, yearly return -37 %).

## Ideas
- `129-01.b1.b1.c1_very-thin-up-day-fades` (from F1, F3, F4, F5, F7): In a rising calm market, an up day traded on volume far lighter than the coin's own 30-day average volume is followed by a fall over the next 3 days, and the lighter that day's volume against the average, the larger the fall.
- `129-01.b1.b1.c2_thin-volume-alone-fades` (from F1, F2, F3, F4): In a rising calm market, an up day traded on lighter volume than the coin's own 30-day average volume is followed by a fall over the next 5 days, and the lighter that day's volume against the average, the larger the fall, whatever the size of the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
