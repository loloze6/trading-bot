---
line: 7.g patterns
backtest: 091-02.c1_falling-market-spike-continues-day-two_1d
idea tested: 091-02.c1_falling-market-spike-continues-day-two
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4194 USD
---
## Findings
- **F1:** The book never held a position, so its record says nothing about the idea: the config clips the long-only component at min 0 and then at max 0, which leaves 0 active bars, 0 trades, 0 % of days in a position and a Sharpe of 0. The step 5 verdict was a mismatch, not a test.
- **F2:** Recomputed from the bars, in coins whose 60-day return is below -10 % and on up days only, the excess return from the close of the day after the rise over the next day grows with the rise in usual moves (its return over the 30-day standard deviation). The slope is +0.806 % per usual move, with t 2.23 clustered by day, over 915 cases on 312 days.
- **F3:** That falling-market day-two continuation points the same way in every year and every coin that has enough cases, but no single year or coin is sure on its own:
- **F4:** The day-two gain sits in the largest rises, not evenly along the grade. The top quintile of falling-market up days (mean 1.83 usual moves) is followed by a +1.40 % excess day two, which is larger than the 0.32 % cost of a trade. Quintiles 1 to 3 are between -0.35 % and -0.03 %.
- **F5:** The brief's give-back is not in the bars:
- **F6:** Small up days of 0 to 1 usual moves in coins down over 30 days are followed by a next-day excess of -0.92 % (t -2.74, 894 cases). The fade does not grow with the rise: 1 to 2 usual moves give +0.04 % (t 0.06). Across about 60 bucket tests this one stands out only weakly, so no idea is drawn from it.
- **F7:** In choppy markets (60-day return between -10 % and +10 %), the 2-day excess from the day after an up day also grows with the rise: slope +2.51 % per usual move, t 2.61, over 203 cases on 121 days. It rests on few cases per coin (only BCH reaches t 2.69), and with this many angles tested I do not count it as standing out.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `091-02.c1.g1_falling-market-spike-day-two` (from F1, F2, F3, F4, F5): In a falling market, the larger a coin's one-day rise measured in its usual daily moves (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin rises over the next day, counted from the close of the day after the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
