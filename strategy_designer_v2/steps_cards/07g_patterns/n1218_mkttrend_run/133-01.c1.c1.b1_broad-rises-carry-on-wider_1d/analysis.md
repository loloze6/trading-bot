---
line: 7.g patterns
backtest: 133-01.c1.c1.b1_broad-rises-carry-on-wider_1d
idea tested: 133-01.c1.c1.b1_broad-rises-carry-on-wider
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4482 USD
---
## Findings
- **F1:** The brief's own situation does not show in the bars. Split by how far a coin lagged the market's 3-day move (scaled to its 3-day swing, signed to the market's side), no quintile shows a coin catching up relative to the market over the next 3 days. All five quintiles have relative-move t between -0.15 and +1.54, on 364 to 392 days each, and the most-lagging quintile is +0.271 % with t 0.85. Kept to broad moves only (absolute breadth at least 0.5), the most-lagging quintile is +0.103 % with t 0.29, under the least-lagging quintile's +0.460 % with t 0.68.
- **F2:** After broad falls, laggards do not fall to join the market. In the most-lagging quintile of down-market cases the coin's 3-day excess return is +0.547 % (t 0.73, 181 days) and it beats the market by +0.538 % (t 1.26). That is the opposite of the brief's catch-up, and not distinguishable from 0.
- **F3:** The tested idea's continuation shows only in the largest market rises, and not beyond chance. The top quintile of the market's scaled 3-day move gives a coin 3-day excess return of +2.136 % (t 2.32, 610 cases, 165 days), against -0.369 % to +0.493 % (t -0.59 to 0.72) in the other four. Its edge over the market itself is only +0.762 % (t 1.79), so most of it is the market's own rise continuing, not something the coin does on its own.
- **F4:** A coin's own large one-day fall is followed by a 3-day move above the market's of +0.571 % (t 2.28, 630 cases, 234 days), in the lowest quintile of the coin's one-day z-score. The opposite tail, the largest one-day rises, also beats the market (+0.464 %, t 1.00), so the pattern is not graded in one direction.
- **F5:** The book gives back most of the coin's rise in rising markets. On days after a rising-trend close it earns 0.115 % a day against the coin's 0.458 % (4,691 coin-days). On days after a choppy close it earns 0.005 % against 0.197 % (2,730 coin-days). This matches step 6's Sharpe below holding's (-0.0144).
- **F6:** No other angle I checked stands out from chance once the number of looks is counted. That covers ten combined regimes, five volatility quintiles, five quintiles of the coin's own 3-day move, and seven weekdays. All excess-return t lie between -1.40 and 1.56. The only relative-move t above 2 is Wednesday's 2.44, a calendar cell with no reason behind it.

## Ideas
- No ideas: Across about 60 cells (lag quintiles in all, broad, up and down markets; market size; regimes; volatility; the coin's own moves; weekdays), the strongest patterns (F3, F4, F6) reach a t of only 2.3 to 2.4. F3 repeats the tested idea, which was judged no effect, and the brief's catch-up never appears (F1, F2), so no pattern is strong enough to support a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
