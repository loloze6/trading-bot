---
line: 7.g patterns
backtest: 059-01.b2.b1_falling-calm-decline-more-coins_1d
idea tested: 059-01.b2.b1_falling-calm-decline-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3917 USD
---
## Findings
- **F1:** The tested situation does not grade the fall that follows. On the 181 non-overlapping 5-day cases in falling calm, the swing-scaled 14-day return has a Spearman correlation of only 0.087 with the 5-day excess return (t 1.08, 156 cases), and its quintile means show no order (-1.36 %, -3.47 %, -1.82 %, -1.05 %, -0.78 %). This agrees with step 5's slope t of -1.17.
- **F2:** In falling calm, the swing-scaled 3-day return does grade the 5-day excess return, and in the theory's direction: the sharper the last three days' fall, the deeper the fall that follows.
- **F3:** The F2 split holds in most windows and coins. The lower half is below the upper half in 5 of the 7 windows where both halves have cases (w8, w12, w13, w14, w18; not w3 or w9). It is also below in all 5 coins (for example BTC -2.86 % against -0.91 %, LTC -3.62 % against -1.27 %).
- **F4:** Falling calm days as a whole are followed by a further fall beyond the coin's drift, but it cannot be told apart from chance: the 5-day excess return averages -1.07 % over 181 cases (t -1.57).
- **F5:** How long the coin has been in falling calm also orders the 5-day excess return, but not consistently across windows.
- **F6:** The F2 effect is large against the cost of a trade, though carried by its lowest quintile. That quintile's -7.48 % excess per 5 days is about 23 times the 0.32 % cost of a trade. The idea as tested has a total move of only +0.10 % per case, 0.3 times the cost.

## Ideas
- `059-01.b2.b1.g1_calm-downtrend-sharp-leg-continues` (from F2, F3, F6, F1): In a falling, calm market, the further a coin's 3-day return has fallen below zero, measured in units of its own 30-day daily swing, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
