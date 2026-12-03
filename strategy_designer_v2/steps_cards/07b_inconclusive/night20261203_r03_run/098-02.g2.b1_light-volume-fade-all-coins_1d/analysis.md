---
line: 7.b inconclusive
backtest: 098-02.g2.b1_light-volume-fade-all-coins_1d
idea tested: 098-02.g2.b1_light-volume-fade-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4129 USD
---
## Findings
- **F1:** Among rising calm days, the next 2-day return falls steadily with where the day closes in its range: +3.17 % after closes in the bottom quarter (49 cases), +0.83 % (97), +0.42 % (119), -0.18 % for closes between 0.75 and 0.9 (72), and +0.10 % for closes in the top tenth (59). The gradient therefore comes from rebounds after low closes. At the high end it is flat, which is the case the brief itself warned of and named as one way its theory is wrong.
- **F2:** Among high closes (top quarter of the range, 131 cases on the 2-day grid), being nearer the high does not mean a larger fall: the slope of the 2-day return on close location is -0.022, t -0.37. This matches step 5's supporting slope of -0.00039, which is on the wrong side and is what kept the verdict from confirming.
- **F3:** Light volume, the tested idea's own addition, adds nothing. High closes on light volume did -0.51 % worse over 2 days than high closes on heavy volume (77 against 54 cases, t -0.65), and the slope of the return on log volume ratio among high closes has t 0.68.
- **F4:** Grading by the size of the day's rise does not help either. Among up days ranked by stretch (close location × rise scaled by its 20-day swing), the quartiles give +1.97 %, +0.16 %, -0.24 % and -0.07 % (55 cases each). The slope is -0.0054 with t -1.21 on 220 cases, and almost all of it is the lowest quartile rising more. Among high-close up days, the scaled-rise terciles give +0.68 %, -0.73 % and -0.25 % (42 each), so there is no growth with the rise.
- **F5:** What remains is a difference that only reaches t of about 2. On the 2-day grid, high closes do -1.06 % worse than other rising calm days (t -1.96, 131 cases), and high closes on up days -1.11 % worse (t -2.03, 126). But their own mean is about zero (-0.06 % and -0.10 %). The other days rise 1.0 %, so this is a missing rise rather than a give-back a short can earn.
- **F6:** The difference is not consistent across time or horizon. By window, situation minus other is positive in w3 (+1.62 %) and w11 (+0.47 %) and negative in w14, w15 and w18. By horizon it reaches t -1.85 at 2 days and -1.83 at 3 days, then disappears at 5 days (+0.09 %, t 0.06).
- **F7:** The size is too small to trade: the total move per case is +0.22 %, which is 0.8 times the 0.30 % cost of a trade, and the unusual move has t 1.72. The test already used all 19 coins on folds A to D, so no more data is available to sharpen it.

## Ideas
- No ideas: The theme's effect is not in the data. In rising calm markets, high closes are followed by a flat 2-day return rather than a fall, and the fall does not grow with nearness to the high (F2), lighter volume (F3) or a larger scaled rise (F4). The whole gradient comes from rebounds after low closes (F1), which is the brief's own condition for its theory being wrong, and the total move is below the cost of a trade on all the data available (F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
