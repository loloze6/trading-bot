---
line: 7.g patterns
backtest: 092-03_light-volume-range-low-fall_1d
idea tested: 092-03_light-volume-range-low-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4615 USD
---
## Findings
- **F1:** Across all grid bars, a light volume day predicts a falling coin, whatever the price situation. Volume here is the log of the day's volume over its mean of the prior 30 days. In the lightest fifth of days the next 5 days' unusual move is -2.37 % (t -2.39 with one day's cases taken together, 221 cases, strength -0.126). In the heaviest fifth it is +3.40 % (t 1.50). The step between the fifths is monotonic: -2.37 %, -1.66 %, -0.66 %, +1.52 %, +3.40 %.
- **F2:** The light-volume fall holds on four of the five 5-bar grid offsets: lightest fifth -2.37 %, -4.49 %, -3.02 % and -2.68 % (day-clustered t -2.39, -2.67, -2.22, -2.14; about 1,050 to 1,105 grid bars each). It vanishes on the fifth offset (-0.33 %, t -0.26). The Spearman correlation of volume ratio against the 5-day move is between +0.05 and +0.12 on the first four offsets.
- **F3:** The pattern is broad rather than carried by one slice of the data. The volume ratio's Spearman correlation with the 5-day unusual move is positive in every year (2017 to 2021, +0.02 to +0.15) and in 10 of 11 coins (CRV -0.14 on 36 cases the exception).
- **F4:** The pattern does not depend on the day's direction or the trend. The lightest fifth falls after down days (-2.80 %, t -2.28, 74 days) and after up days (-1.77 %, t -1.10, 48 days). Its mean move is negative in falling (-1.75 %), choppy (-3.94 %, t -1.94) and rising (-2.91 %, t -1.47) 60-day trends.
- **F5:** The same grading shows on a 5-day volume average and on the next day. A light 5-day average volume against the prior 30 days gives -2.74 % over 5 days (t -2.10, 209 cases, lightest fifth). Over 1 day, on all bars, the lightest fifth gives -0.55 % (t -2.17, 522 days) and the heaviest +0.78 % (t +2.19, 543 days).
- **F6:** The tested idea's own volume grading is not in the data. At closes within 2 % of the 30-day low after a flat month (only 21 grid cases), the next 5 days fell in every volume third: light -5.5 %, mid -5.5 %, heavy -12.2 %. That is the opposite order to the idea's.
- **F7:** The tested book had little to capture. Per case its total move was +0.07 % against a 0.37 % trade cost, because the coins' normal drift ran -0.68 % against the short. The F1 light-volume move is several times larger: -2.4 % per 5 days in the lightest fifth, about 6 times the cost, with strength 0.13 against the usual 0.05.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `092-03.g1_light-volume-precedes-falls` (from F1, F2, F3, F4, F7): The lighter a coin's daily volume compared with its average volume over the past 30 days, the larger the coin's fall over the next 5 days.
- `092-03.g2_week-of-thin-volume-falls` (from F5, F1, F3): The lighter a coin's average daily volume over the last 5 days compared with its average over the 30 days before, the larger the coin's fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
