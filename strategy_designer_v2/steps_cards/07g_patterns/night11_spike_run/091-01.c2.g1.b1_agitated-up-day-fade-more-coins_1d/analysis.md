---
line: 7.g patterns
backtest: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d
idea tested: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3658 USD
---
## Findings
- **F1:** In falling coins (60-day return below -10 %), the next-day move after a day depends on the day's size in usual moves, but the brief's grading does not hold. Middling days, the 3rd and 4th fifths of the day's return over its 30-day swing, are followed by -0.75 % (t -2.05, n 150) and -0.81 % (t -2.25, n 148) against drift, about -0.78 % together (t about -3.0, n 298). The largest up days, the top fifth, are followed by only -0.38 % (t -0.91, n 106). So the give-back does not grow with the rise.
- **F2:** Over the next three days on the non-overlapping 3-day grid, the top fifth of up days in falling coins is followed by -2.39 % against drift (t -2.05). That rests on only 41 cases, and it is one cell of about 70 compared, so it does not stand out from chance.
- **F3:** In falling coins, the bottom fifth of days (large falls) is followed by +0.93 % the next day (t 2.40, n 173). This is the falling-market rebound the profile map already holds in 16 long strategies in falling agitated.
- **F4:** The book's own shorts gain +0.40 % (n 146), +0.18 % (n 223) and -0.30 % (n 154) per next day across the 3rd to 5th fifths of day size. None is significant, and the pattern runs against the theory's grading: the bigger the up day, the worse the short.
- **F5:** The book is the coin's next-day move with its sign reversed. On its worst 5 % of days (46 days, mean -3.34 %) the coin rose +8.61 %, and on its best 5 % (+3.39 %) the coin fell -8.91 %. Its short gain is +0.94 % (t 1.84) in 2018, then -0.08 % in 2020 and -0.38 % in 2021, so it depends on the year.
- **F6:** A close near the day's high is followed by a next-day fall in falling coins: the top fifth of close location gives -0.72 % (t -1.94, n 126). In rising coins the same fifth gives a rise of +0.99 % (t 1.90, n 223). The only strong cell is the first 60 bars of each window, where no trend is known: -1.17 % (t -3.84, n 373). This cannot be placed in a profile, and the falling-market close-height fade is already held (060-01.g1.d2.d1).
- **F7:** Fridays are followed by +0.65 % against drift (t 2.58, n 567). This is one of seven weekdays with no reason behind it, so it is not a finding that stands out.

## Ideas
- No ideas: Across about 70 cells (trend by day size, close location, swing level, weekday, year, coin), nothing new stands out from chance. The only pattern with a t beyond 3, a close near the high, cannot be placed in a profile, and its falling-market form is already held. The theory's own grading, a larger rise given back more, points the wrong way next day (F1, F4) and rests on 41 cases over three days (F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
