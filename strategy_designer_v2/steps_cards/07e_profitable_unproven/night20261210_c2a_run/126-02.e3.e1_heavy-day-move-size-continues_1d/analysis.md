---
line: 7.e profitable but not proven
backtest: 126-02.e3.e1_heavy-day-move-size-continues_1d
idea tested: 126-02.e3.e1_heavy-day-move-size-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4423 USD
---
## Findings
- **F1:** The book's gain rests on one coin and one year. ETH carries 1.83 of the 2.22 summed daily book return on regime days, and 2017 carries 1.32 of it (window w4 alone: 1.02 on 17 days in a position). The 10 best days sum to 1.79, which is 81 % of the total.
- **F2:** Holding the coin explains about half the gain: the position times the coin's mean daily return makes up 50 % of the book's summed return (0.498).
- **F3:** The book does not beat holding the same coins on the same regime days once ETH or 2017 is removed:
- **F4:** Away from ETH and 2017, the heavy-volume up days that the book trades do not continue:
- **F5:** The tested grading by the size of the day's move does not show on all heavy days. Across rising calm up days with volume at least 2 times the mean, the 5-day unusual move by scaled-rise tercile is -2.1 %, +9.0 % and +3.5 % (21 cases each), which does not rise in order.
- **F6:** Volume level, the brief's own variable, grades the 5-day move on rising calm up days, but the evidence is weak:
- **F7:** Light-volume up days in rising calm are followed by a fall:

## Ideas
- `126-02.e3.e1.e1_light-volume-rise-fades` (from F7, F6): In a rising, calm market, an up day traded on volume below the coin's own 30-day average is followed by a fall over the next 5 days, the larger the lighter that day's volume is against that average.
- `126-02.e3.e1.e2_up-day-volume-graded-continuation` (from F6, F5, F4): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
