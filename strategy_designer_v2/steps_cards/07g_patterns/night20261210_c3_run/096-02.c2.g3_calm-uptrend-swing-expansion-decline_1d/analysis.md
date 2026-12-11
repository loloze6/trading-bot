---
line: 7.g patterns
backtest: 096-02.c2.g3_calm-uptrend-swing-expansion-decline_1d
idea tested: 096-02.c2.g3_calm-uptrend-swing-expansion-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4106 USD
---
## Findings
- **F1:** In rising calm markets the brief's situation shows no decline. On down days closing in their lower third, the 5-day excess return is -1.77 % (t -0.94, 44 grid cases) and the 10-day one is -0.04 % (t -0.01, 20 cases). The slope on the day's width against its 90-day average range has t +0.59 and +0.02, so the decline neither appears nor grows with the width.
- **F2:** The tested forecast does not grade what follows in rising calm. The slope of excess return on the forecast has t -0.82, -0.22 and +0.83 at 5, 10 and 15 days (283, 141 and 92 grid cases). By quintile of the day's width, the 10-day excess return runs +2.4 %, -0.7 %, +2.2 %, -4.5 % and +5.2 %, with no order.
- **F3:** The one pattern that stands out in rising calm is the distance of the close below its 20-day high, and it points the other way from mean reversion. Its slope on forward excess return has t +3.29 at 5 days (245 cases), +3.02 at 10 days (115) and +4.00 at 15 days (78, correlation 0.42). The quintile deepest under the high is followed by -6.54 % over 10 days (t -3.10, 23 cases), and the quintile nearest the high by +12.0 % (t +2.27).
- **F4:** Past returns line up with F3: the 5-day return has slope t +3.34 at 10 days and the 10-day return t +2.90 at 15 days. Coins that have been rising in rising calm keep rising, and coins that have been falling keep falling.
- **F5:** The book's worst short days come when its coins are running up. On its worst decile of short days the book loses -8.26 % a day, the coin's 20-day return is +24.6 % and the coin's next-day return is +8.9%. On its best decile it gains +6.52 % and the coin's next day is -7.5 %. Its losses are shorts held against strong climbs.
- **F6:** Weekday effects in rising calm are within chance given the many angles examined. The next-day excess return is -0.71 % on Mondays (t -2.01, 204 bars) and +0.72 % on Fridays (t +2.06, 205 bars).

## Ideas
- No ideas: The brief's effect is not in the data (F1, F2). The only pattern that clearly stands out, decline graded by depth under the 20-day high (F3, F4), repeats the nearness-to-high and range-position ideas already held in rising calm on the short side (034-01, 035-01.b1, 058-02.b1.b2.b1.b2.b1), so it is not a discovery.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
