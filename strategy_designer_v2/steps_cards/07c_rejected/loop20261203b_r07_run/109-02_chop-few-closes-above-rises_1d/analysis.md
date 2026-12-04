---
line: 7.c no effect
backtest: 109-02_chop-few-closes-above-rises_1d
idea tested: 109-02_chop-few-closes-above-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5703 USD
---
## Findings
- **F1:** The tested count barely forecast the 5-day return inside the regime: the raw share of the prior 30 closes at or below today's close had a 5-day slope t of 1.62 (102 non-overlapping cases), which falls to 1.07 with the cases of one day taken together (67 days), and the recorded forecast alone had a t of 0.87 (129 cases).
- **F2:** Near the month high, the coins that rose were the ones that had just pulled back. With the month rank at least 0.6 and a negative 5-day return, the excess return was +8.4 % over 5 days (13 cases) and +5.4 % over 3 days (26), against +2.8 % (39) and +1.1 % (64) for the same rank after a 5-day rise. Low-rank coins after a fall gave −2.6 % over 5 days (32) and −3.4 % over 3 days (44).
- **F3:** Inside the regime, month rank and the recent move pull in opposite directions when read together. For the next day, rank had t +2.43 and the 3-day return t −3.07 (509 cases). For the next 2 days they had t +2.53 and −2.28 (254). For the next 3 days, distance to the 30-day closing high had t +2.23 and the 1-day return t −1.96 (170). Read alone, the recent move hides the rank's effect.
- **F4:** A combined score (month rank minus the 3-day return in units of the coin's daily swing) forecast the excess return with day-clustered slope t of 2.24 at 1 day (334 days), 2.47 at 2 days (167 days) and 2.37 at 3 days (111 days), fading to 1.34 at 5 days (67 days). Rank alone at the same horizons gave only 0.82, 1.25, 1.33 and 1.07.
- **F5:** The move is large enough to pay a trade. Over 3 days, the top tercile of the combined score earned +2.5 % excess and +3.4 % in total (57 cases), against −1.0 % excess and −0.03 % in total for the bottom tercile. The +3.4 % total is about 11 times the 0.30 % cost of a trade.
- **F6:** The effect's horizon is short. Rank's slope t was 1.85 at 3 days, 1.62 at 5, 1.24 at 10 and −0.58 at 20. Coins whose 5-day return was in the top quintile (+23.8 % on average) gave −0.99 % excess the next day, against +1.42 % for the fourth quintile: a sharp recent run reverses rather than continues.
- **F7:** The combined score's effect is uneven across coins and years. Its 3-day t was positive on all 5 coins, but only XRP reached 2.10; the others ranged from 0.19 to 1.06. By year it was 3.07 in 2021 (66 cases), 1.40 in 2020 (68) and about 0 in 2017 and 2019 (24 and 12 cases).
- **F8:** Outside the choppy agitated regime, the month rank's 5-day slope t was 4.57 (735 cases), so the plain "near the month high carries on" effect is stronger outside the box than inside it.

## Ideas
- `109-02.c1_chop-dip-near-month-high` (from F2, F3, F4, F5): In a choppy, agitated market, the higher a coin's close sits among its past 30 days' closes and the more it fell over the last 3 days relative to its usual daily swing, the more it rises over the next 3 days.
- `109-02.c2_chop-one-day-dip-below-high` (from F3, F4, F6): In a choppy, agitated market, the closer a coin's close sits to the highest close of its past 30 days and the more it fell on the last day, the more it rises over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
