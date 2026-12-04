---
line: 7.g patterns
backtest: 106-01_down-day-range-bottom-rebound_1d
idea tested: 106-01_down-day-range-bottom-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3900 USD
---
## Findings
- **F1:** In choppy agitated bars, the day's own return grades the next day's move against the coin's drift, and this is the strongest signal among the 30 feature-and-horizon readings tried. Over 762 one-day cases the slope t is -4.72. The quintile with the largest falls earns +2.31 % over the next day against -0.21 % for the largest rises (Welch t -2.73). That gap is about 8 times the 0.27 % cost of a trade.
- **F2:** The same reversal reads on the last three days' return, with a 1-day slope t of -3.73 over 751 cases. The deepest-fall quintile earns +1.45 % against -0.21 % for the top quintile. Scaled by 20-day volatility, the day's move still grades the next day, though more weakly (slope t -2.41, 679 cases, +1.94 % against +0.11 %).
- **F3:** The effect is a next-day effect and fades quickly. Over 3 days the day's-return slope t is -1.82 with 252 cases, and over 5 days it is -0.58 with 147 cases. The rebound after a sharp down day is mostly paid within one day.
- **F4:** Where the close sits in its own day's range also grades the next day strongly (slope t -3.19, 768 cases). Closes at the day's low earn +1.65 % and closes at the day's high earn -1.31 % (t -4.34). This repeats the low-close rebound books the map already holds in choppy agitated long (077-01, 077-03.d1), so it is not new.
- **F5:** The tested idea's measure, the close's place in the 20-day range, does not grade the move at any horizon. Slope t is -0.89 at 1 day (684 cases), -0.32 at 3 days (225) and +0.16 at 5 days (135). On down days, the bottom quarter of the range earns +0.46 % over 3 days against +4.18 % in the 0.5–0.75 band (35 and 18 cases), so there is no monotone grading.
- **F6:** Choppy agitated bars as a whole carry a higher 3-day excess return than the coins' other bars: +0.93 % over 258 cases against -0.11 % over 2289. The book's active days correlate 0.80 with the coin's own return, which says the book mostly earns the regime's drift and not the range-floor timing.
- **F7:** Weekday and range-width splits in the regime show nothing beyond chance on the small groups. Weekday 3-day means run from -2.3 % to +4.6 % on 35–42 cases each. Wide-range down days earn +2.2 % against -1.3 % for narrow ones, on 28–36 cases.

## Ideas
- `106-01.g1_choppy-agitated-sharp-fall-next-day-rebound` (from F1, F2, F3, F5): In a choppy, agitated market, the larger a coin's fall over the last day, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
