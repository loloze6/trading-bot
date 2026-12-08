---
line: 7.b inconclusive
backtest: 114-04_many-down-days-continue_1d
idea tested: 114-04_many-down-days-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5433 USD
---
## Findings
- **F1:** The positive main measure rests on one coin. On my 14-day grid, DOGE alone gives +21.9 % excess short return per case (t 5.16, 18 days), while BTC gives +0.4 % (t 0.19), XMR -1.2 % (t -0.39), XRP -0.7 % (t -0.15) and ATOM -5.5 % (t -1.07). Without DOGE, the falling-28-day cases with a short forecast average -0.31 % (t -0.13, 288 cases, 84 days). So the step-5 mean of +1.48 % (t 1.28) is one coin, not a shared effect.
- **F2:** The smoothness the idea grades on works against it in falls. Across all falling-28-day grid cases (303 cases, 84 days), the smoothest quartile of the loss's spread earns -3.0 % excess short (t -0.68), and the jumpiest earns +3.8 % (t 1.48). Without DOGE the same quartiles give -3.8 % (t -0.85) and +1.8 % (t 0.71).
- **F3:** Comparing equal-sized falls, smooth falls do not continue more than jumpy ones. In each tercile of the 28-day fall's size, the smoother half earns less than the jumpier half: smallest -5.8 % vs -0.2 %, middle +3.0 % vs +3.2 %, largest +0.1 % vs +3.6 %. Every t is under 1.4.
- **F4:** The share of down days does not grade the move either. Its quartiles give -1.4 %, +5.9 %, +0.5 % and +1.0 % (only the second has t 2.42, and the order is not monotonic). The plan's absolute forecast is no better: its quartiles give -4.2 %, +5.9 %, +3.4 % and +0.9 %. The Spearman correlation of the excess return with the absolute forecast is only 0.07.
- **F5:** The effect does not live in the regime where a continued fall belongs. In the falling trend the excess short return is -1.5 % (t -0.50, 154 cases, 51 days), including -4.9 % in falling agitated. It is positive only in rising (+5.2 %, t 1.28) and choppy (+3.9 %, t 1.26), with no t above 2 in any regime.
- **F6:** The mirror side shows no clear smoothness grading either. For 28-day rises, the smoothness quartiles give +2.9 %, +2.4 %, +3.9 % and +3.6 % excess continuation, all with t under 1. Within the size terciles, the smoother half wins once and loses once.
- **F7:** The horizon does not rescue it, and the book loses money. The excess short return is +1.6 % at 7 days (t 1.43), +1.5 % at 14 days (t 0.65) and +3.5 % at 28 days (t 0.81). The unusual move is +0.71 % per case (t 0.61, strength 0.043) against a total move of -1.73 % and a cost of 0.30 % per trade. The book's Sharpe is -0.89 and its yearly return -12.8 %.

## Ideas
- No ideas: The theme's effect is not in the data. The positive mean is one coin (F1), and smooth falls continue no more than jumpy ones of the same size, slightly less (F2, F3), with no grading on the mirror side (F6) or in the falling regime (F5). That is the brief's own stated way of being wrong, so no amended or larger-data version is worth testing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
