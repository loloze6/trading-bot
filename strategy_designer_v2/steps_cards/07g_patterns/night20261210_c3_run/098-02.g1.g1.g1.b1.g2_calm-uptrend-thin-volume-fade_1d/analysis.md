---
line: 7.g patterns
backtest: 098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d
idea tested: 098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4090 USD
---
## Findings
- **F1:** Inside rising calm markets, on the 2-day grid (bars of the explore half), splitting all cases by whether the day's volume was below its prior 20-day mean, the day rose, and the day closed in the upper half of its range shows the thin-volume fade lives almost entirely in one cell. Thin-volume up days that closed high were followed by an excess 2-day fall of +1.12 % (t 2.05, 182 cases). The other three thin-volume cells were near zero: -0.17 % (t -0.21, 92), +0.24 % (t 0.31, 49) and -0.67 % (t -0.46, 24).
- **F2:** The same strong-close up days on volume above the 20-day mean were followed by the opposite, an excess 2-day rise (excess fall -1.01 %, t -1.18, 118 cases). Volume is what separates a strong close that gives back from one that holds.
- **F3:** The volume gradient over all rising calm 2-day cases is not monotonic, so the tested idea's grading is weak. The lightest quintile (log ratio -0.94) gave +1.25 % excess fall (t 2.05, 120 cases) and the heaviest (+0.73) gave -1.42 % (t -1.93). The three middle quintiles alternated: -0.58 %, +0.44 %, -0.04 %.
- **F4:** By where the day closed in its range, the excess 2-day fall was negative in the lower three quintiles (-0.52 %, -0.66 %, -1.11 %) and positive in the upper two (+1.68 %, t 2.20; +0.96 %, t 1.41). This matches the brief's strong-close give-back, but it is not cleanly graded.
- **F5:** Over 5 days the high end runs the other way, as continuation. Cases in the top quintile of 5-day scaled rise had an excess fall of -7.00 % (t -2.53, 47 cases), and those nearest the 20-day high had -7.29 % (t -2.76, 47). This is long-side momentum the regime map already holds many times in rising calm (058-03, 107-*, 110-*), so it is no discovery and it is off this research's short side.
- **F6:** The book loses on its own days in a position. On rising calm coin-days with a short held, its mean daily return was -0.100 % against the coin's +0.072 % (927 coin-days). On days out of position the coin rose +0.70 % a day (521 coin-days). The signal does avoid the strongest days, but its blanket short on every thin day pays the regime's drift. Per case its total move, +0.14 %, is only 0.5 times the 0.29 % cost.
- **F7:** The thin-volume fade is unstable across years (excess 2-day fall on thin days: 2016 -0.58 %, 2017 -3.21 %, 2019 +1.27 %, 2020 -0.22 %, 2021 +1.59 %). Monday cases showed +1.84 % (85 cases) against -0.9 % to +0.5 % on the other weekdays. About 80 cells were read across all angles, so the t of 2.05 in F1 is only suggestive and the Monday pattern is not counted as a finding.

## Ideas
- `098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade` (from F1, F2, F4, F6): In a rising, calm market, a day that rises and closes near its high on volume light against the coin's average of the past 20 days is followed by a fall over the next two days, larger the lighter that day's volume and the nearer its close to the high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
