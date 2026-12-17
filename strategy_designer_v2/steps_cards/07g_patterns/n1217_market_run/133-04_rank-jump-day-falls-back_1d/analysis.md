---
line: 7.g patterns
backtest: 133-04_rank-jump-day-falls-back_1d
idea tested: 133-04_rank-jump-day-falls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5537 USD
---
## Findings
- **F1:** The tested situation carries no reversal: in the top fifth of the coin's one-day place among the market's coins, the coin's unusual move over the next 3 days was +0.53 % (t 0.70, non-overlapping cases), the opposite of the predicted fall, and the place and the 3-day unusual move were unrelated (Spearman 0.007, p 0.70); this matches step 5 (+0.09 %, t 0.51, 2944 days).
- **F2:** The book loses on the coin's biggest rises: on its worst 1 % of days the coin rose +25.2 % on average (93 coin-days, smallest +6.4 %), and on its best 1 % the coin fell −15.9 %. The short side sits against a coin's breakout days, which keep going rather than give back.
- **F3:** When a coin's place among the market's coins by the day's move fell sharply from the previous day, the coin kept falling. In the bottom tenth of the day-on-day change of place, the 3-day unusual move was −1.68 % (t −2.41, 300 cases on 260 days) and the 1-day move was −0.52 % (t −2.05, 810 days). The tenths in between stay near 0 (−0.40 % to +1.09 %, |t| < 1.5), so the effect sits in the tail and is not smooth.
- **F4:** The rank-drop continuation of F3 is not stable across time or coins, so it barely stands out after about 60 groupings. It was −2.75 % (t −2.86, 147 days) in windows w1–w13 but only −0.39 % (t −0.39, 113 days) in w14–w18. It was negative on 8 of 10 coins, strongest on DOGE (−3.81 %, t −2.49) and LTC (−2.85 %, t −2.41). Its move per case (−1.68 % over 3 days) is about 5 times the 0.34 % cost of a trade.
- **F5:** After the coin's own largest one-day falls it rebounded the next day, then faded. In the bottom tenth of volatility-scaled returns the next-day unusual move was +1.33 % (t 1.91, 295 days), but over 3 days it was +0.22 % (t 0.18). Most of it came from w14–w18 (+2.18 %, t 1.80, against +0.38 %, t 0.66 earlier). This is a fall-rebound pattern the regime map already holds many times on the long side.

## Ideas
- `133-04.g1_rank-collapse-keeps-falling` (from F3, F4, F1): When a coin's place among the market's 25 large coins by the day's move drops from near the top the day before to near the bottom today, the coin keeps falling over the next three days. The more places it lost from one day to the next, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
