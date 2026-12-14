---
line: 7.g patterns
backtest: 077-01.g1_choppy-agitated-wide-high-close-fade_1d
idea tested: 077-01.g1_choppy-agitated-wide-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5741 USD
---
## Findings
- **F1:** Across all 600 choppy agitated coin-days (416 days), the short's next-day gain against drift is -0.37 % with by-day t -1.12. Holding a short in this regime earns nothing on its own, and the tested book's 0.30 % total move per case only equals the 0.31 % cost of a trade.
- **F2:** The close's place in the day's range, graded and taken on every regime day, points against the next day with by-day t 2.15 (600 cases, 416 days). Most of that comes from the low-close side: the lowest close-location quintile is followed by a rise (short gain -1.15 %, t -2.08), while the highest gives a short gain of only +1.02 % (t 1.81).
- **F3:** On the short side alone (close above mid-range), the grading by close location is not reliable: t 1.65 on 328 cases and 244 days. The upper half minus the lower half is +0.66 % against -0.66 %, with t 1.29 and -0.95. After a high close the fade is gone by day 2 (t 0.24) and day 3 (t -0.26).
- **F4:** The day's width against its 30-day mean grades nothing: the graded t is -0.08 (497 cases), and the widest quintile has a short gain of -1.09 % (t -1.65), the wrong way for the tested idea. Among high closes the width terciles run from t 0.12 to 1.32 with no order.
- **F5:** Low volume is the only other angle near a signal for shorts.
- **F6:** The other angles tested show only noise:

## Ideas
- No ideas: Over about 60 comparisons in choppy agitated markets, nothing on the short side stands clear of chance. The only near-signal, a fade after low-volume rises (t 1.87 to 2.03, F5), rests on 48 to 100 cases concentrated in two coins. The one graded effect with t above 2 (F2) is carried by low closes followed by rises, which is the long side and is already held on the map (077-01, 076-02.b1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
