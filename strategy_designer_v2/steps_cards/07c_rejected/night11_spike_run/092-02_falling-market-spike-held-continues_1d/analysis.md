---
line: 7.c no effect
backtest: 092-02_falling-market-spike-held-continues_1d
idea tested: 092-02_falling-market-spike-held-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4015 USD
---
## Findings
- **F1:** The day-two return after a falling-market spike grows with the size of the spike, not with how well day one held it. On the 85 recomputed regime bars (the day after the spike), the excess next-day return is −1.12 % for the smallest third of spikes (t −1.39, 26 cases), +3.25 % for the middle third (t 1.45, 26) and +3.61 % for the largest third (t 1.82, 26). Largest minus smallest gives Welch t 2.21, and the Spearman correlation of spike size with day two is +0.33. The plan's standardised held_rise component correlates with day two at only +0.015, so the test graded on the one variable that carries nothing.
- **F2:** Day two is positive whether or not day one held. Counting from the spike itself in the falling profile, day two earns +1.79 % excess after a down day one (t 2.40, 34 cases) and +4.17 % after an up day one (t 1.92, 27). On regime bars, up minus down day one gives Welch t only 0.97. Among the largest spikes, a down day one still gives +3.25 % on day two (t 2.75, 16 cases).
- **F3:** Measured from the spike's close in a falling market, day two earns +2.86 % excess (t 2.70, 61 spikes). Its largest third earns +4.58 % (t 3.00, 20), and the Spearman correlation of spike size with day two is +0.26. Day one carries nothing (+0.62 %, t 0.52), and neither do the rising profile (day two +0.82 %, t 0.63, 116 spikes) or the choppy one (+1.96 %, t 1.25, 44).
- **F4:** Over the four days from day one's close to day five, a held day one carries on: an up day one is followed by +7.26 % excess (t 2.31, 27 spikes) and a down day one by −0.74 % (t −0.66, 34). On regime bars, the top third of the two-day return in usual moves earns +5.00 % on day two (t 1.79) against +0.04 % for the bottom third. The grading exists in the raw held rise; the 60-bar standardisation of a sparse regime removed it.
- **F5:** The grading by spike size sits in the earlier windows. In w1–w12, the largest third earns +5.51 % on day two (t 2.50, 18 cases); in w13–w18 it earns −0.68 % (t −0.17, 8 cases). By coin, BCH (+5.48 %, 18 cases, t 1.77) and XMR (+3.06 %, 12, t 1.73) carry the effect, while DOGE (−1.11 %, 5) and GRT (−4.93 %, 3) point the other way.
- **F6:** The day-two move in the top two thirds (+3.2 % to +3.6 % per case) is about ten times the 0.32 % cost of a trade. If the effect holds, its size is not the obstacle. The spikes are rare, though: 61 in the falling profile over the explore half, which is why the book traded only 0.008 times a day.

## Ideas
- `092-02.c1_falling-spike-size-day-two` (from F1, F2, F3, F6): In a falling market, after a one-day rise that is large against the coin's usual daily moves, the larger that rise in usual daily moves, the larger the coin's rise on the second day after it (from the next day's close over one day), whatever the next day did.
- `092-02.c2_held-spike-four-day-continuation` (from F4, F2, F6): In a falling market, after a one-day rise that is large against the coin's usual daily moves, the more of the gain the next day keeps (the two-day return in usual daily moves), the larger the coin's rise over the following four days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
