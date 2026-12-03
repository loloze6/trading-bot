---
line: 7.c no effect
backtest: 060-02_falling-calm-low-to-close-fade_1d
idea tested: 060-02_falling-calm-low-to-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4026 USD
---
## Findings
- **F1:** In the explore half, the plan's cases (push ≥ 1 usual move in falling calm; 189 cases on 131 days, the same bars as the forecast) were followed by a next-day excess return of -0.57 %, with a day-clustered t of -1.68. The fall was not specific to the push. The other falling-calm days fell -0.24 % (t -1.12), the regime as a whole fell -0.20 % (t -1.07), and the case-minus-non-case difference is only -0.33 % (Welch t -0.98). The weakness belongs to the falling-calm regime, not to the push. Over all windows, step 5 reads +0.09 % unusual move against the short (t 0.51).
- **F2:** The cases' fall comes from one coin. LTC's 91 cases fell -1.22 % (t -2.85), and LTC's whole regime fell -0.43 % (t -2.01). Without LTC, the cases fell +0.03 %, i.e. no fall at all (t 0.07, 98 cases). BTC (+0.13 %, 59 cases), XMR (+0.22 %, 24) and XRP (-0.04 %, 12) show nothing.
- **F3:** The brief's grading by width is reversed. By range in usual moves, the widest fifth of falling-calm days was followed by +0.17 % (t 0.45), while the second-narrowest fell -0.84 % (t -2.60). Inside the cases, the slope of the next-day return on the push is only -0.72 % per usual move (t -1.48). Step 5's slope over all windows has the wrong sign (-0.0008).
- **F4:** The largest up days did not fade either. The top fifth of day returns (in usual moves) was followed by -0.09 % (t -0.30), and the top fifth of close-minus-open by -0.15 % (t -0.43). The next-day falls sit on middling up days: day-return quintiles 3 and 4 fell -0.65 % (t -2.60) and -0.89 % (t -2.41), and body quintile 4 fell -0.96 % (t -2.41). That is a hump, not a grade.
- **F5:** The one part of the brief's situation with a rough grade is where the close sits inside the day's own range. From the lowest to the highest fifth of close location, the next day returned +0.13 % (t 0.40), +0.01 %, -0.52 % (t -1.82), -0.15 % and -0.48 % (t -1.95; 186 cases each). The step is weak, and it does not separate up days that closed high (-0.41 %, t -1.49) from up days that closed low (-0.46 %, t -0.58).
- **F6:** The idea is far too small to trade. Per case, the total move is +0.02 % against a cost of 0.32 % per trade, and the book lost (Sharpe -0.76, -33.5 % a year).

## Ideas
- `060-02.c1_close-location-next-day-fade` (from F5, F3, F1): In a falling, calm market, the nearer a day's close sits to the day's high within that day's own range, the larger the coin's fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
