---
line: 7.c no effect
backtest: 123-02_lower-highs-count-weekly-fall_1d
idea tested: 123-02_lower-highs-count-weekly-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4073 USD
---
## Findings
- **F1:** In the falling agitated regime the coins rose over the next 7 days instead of falling, whatever the count of lower highs. On the 342 in-regime starts (every offset of the 7-day grid), the mean 7-day return was between +1.8 % and +8.8 % in every count bin. In short terms the mean drift-adjusted gain was negative in all 5 bins, from -0.4 % to -7.7 %. Step 5's size agrees: total move -1.97 % and unusual move -1.17 % per case for the short side (t -1.26, 178 days).
- **F2:** The rise was largest after few lower highs, not smallest after many. With 0 to 3 lower highs in 10 days, the short's drift-adjusted gain was -7.7 % (59 starts; next 7 days +8.8 % after day 1). With 4 to 5 it was -0.4 % (70 starts), and with 6 to 10 it was -2.3 % (69 starts). On offset 0 alone, 0 to 3 lower highs gave -9.3 % (t -2.15, 12 cases). Many lower highs only shrink a rise; they never bring a fall.
- **F3:** The gradient leans the idea's way but cannot be told from noise.
- **F4:** A longer streak did not bring a fall. The next 7 days returned +6.0 % after a streak of 0 days (179 starts), +4.6 % after 1, +4.7 % after 2, and +1.9 % after 3 or more (31 starts, short gain -0.04 %).
- **F5:** No coin or year carries the effect. The count-to-gain correlation was +0.32 on ZEC (63 starts) and +0.24 on XMR (78), +0.08 on BTC (149) and -0.17 on ATOM (52). By year it was -0.00 to +0.13. In-regime 7-day returns were positive in every year (+1.4 % in 2019 to +9.9 % in 2018).
- **F6:** The forecast's direction has no effect anywhere else either.

## Ideas
- No ideas: The theme's effect is not in the data for a short trader. In falling agitated markets the coins rose over the next 7 to 14 days after any count or streak of lower highs (F1, F4). More lower highs only made that rise smaller, with no t above about 1 (F2, F3). No coin, year or horizon showed a fall a short position could earn (F5, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
