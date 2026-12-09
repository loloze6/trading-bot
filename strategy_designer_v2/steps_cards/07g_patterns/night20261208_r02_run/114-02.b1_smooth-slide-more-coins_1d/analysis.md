---
line: 7.g patterns
backtest: 114-02.b1_smooth-slide-more-coins_1d
idea tested: 114-02.b1_smooth-slide-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5752 USD
---
## Findings
- **F1:** The idea's grade is absent. Across quintiles of the 28-day return times its smoothness, the 14-day excess return goes -0.6 %, -3.3 %, +4.5 %, +8.7 %, +2.3 % (t -0.18, -1.55, +1.22, +1.32, +0.64; 122 to 123 cases, 36 to 70 days each), with no steady order, matching step 5's slope t of +0.17 on 1105 cases over 207 days.
- **F2:** Smoothness does not separate the slides. After a 28-day fall, the 14-day excess return in the low, mid and high smoothness terciles is +1.7 % (t 0.47, 100 cases), -3.5 % (t -1.53, 107 cases) and -0.9 % (t -0.26, 96 cases), so the smoothest falls do not continue more than the jumpiest.
- **F3:** Smoothness does not separate the rises either, and the jump measure leans the wrong way. After a 28-day rise, the excess by smoothness tercile is +2.0 %, +4.2 % and +1.8 % (all t under 0.9). By the share of the largest day in the 28-day path, it is -3.3 % for the least jumpy tercile (t -1.03) against +4.4 % for the most jumpy (t 1.15): opposite to the brief, and not told from chance.
- **F4:** The book's loss is spread over every regime rather than coming from one. Its mean contribution per coin-day is negative in falling calm (-0.12 %, t -0.95, 1910 coin-days, 76 % of them short), falling agitated (-0.09 %, t -1.06) and rising agitated (-0.00 %, t -0.03). Only choppy calm is positive (+0.11 %, t 0.87), so no regime holds a hidden working part.
- **F5:** The one pattern that stands out is already held. In a rising market, the next day's return grows with the coin's 7-day return scaled by its 90-day swing: +0.27 % (t 0.84, 276 days) near zero, +1.15 % (t 2.64, 178 days) for a moderate rise, +2.56 % (t 3.23, 127 days) for a large rise. This is rising-market continuation, which the map already lists (034-01.e1, 038-02, 103-02.d1.e2, 107-02.b1.e1), so it is not a discovery.
- **F6:** The other angles did not stand out once the number of looks (about fifteen tables) is counted:

## Ideas
- No ideas: The theme's effect (smooth moves carrying on more than jumpy ones) is not in this backtest's data (F1–F3); the one pattern that stands out, rising-market continuation (F5), is already held on the regime map; and no other angle stood out beyond chance given how many were looked at (F4, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
