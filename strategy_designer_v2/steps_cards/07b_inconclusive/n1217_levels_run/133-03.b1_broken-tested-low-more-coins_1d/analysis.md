---
line: 7.b inconclusive
backtest: 133-03.b1_broken-tested-low-more-coins_1d
idea tested: 133-03.b1_broken-tested-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2465 USD
---
## Findings
- **F1:** The tested idea's effect points the predicted way but falls short of the bar. Step 5 measured an unusual 5-day fall of +0.63 % per case, t 1.82 over 1036 cases on 731 days, with a positive slope on the forecast. On the explore half it is +1.27 % per case (t 1.80, 264 cases).
- **F2:** The fall keeps growing past the plan's 5 days. On the explore half the unusual move in the short direction is +0.27 % at 1 day (t 0.94), +0.65 % at 3 days (t 1.29), +1.27 % at 5 days (t 1.80), +2.94 % at 10 days (t 2.39, 253 cases) and +4.01 % at 20 days (t 2.25, 235 cases). The 5-day test reads the move before most of it has happened.
- **F3:** The effect lives in calm markets. Breaks while the coin is calm fall an unusual +2.30 % over 5 days (t 2.63, 146 cases). In agitated markets they move −0.79 % (t −0.46, 32 cases), and with the agitation unknown +0.30 % (t 0.24, 86 cases). Within calm, falling calm gives +2.93 % (t 2.46, 88 cases) and choppy calm gives +5.10 % over 10 days (t 3.15, 36 cases).
- **F4:** The grading by touches and nearness shows, but it is noisy. The lowest quartile of the raw level value gives −0.14 % (t −0.10, 61 cases) and the highest +2.45 % (t 1.96, 68 cases). The coins split: DOGE +11.7 % (t 3.47, 10 cases), XRP +2.87 % (t 1.91) and ETH +2.17 % (t 1.92) against XMR −0.60 % (t −0.44, 59 cases). This spread drowns a small mean.
- **F5:** The book cannot pay at 5 days. The total move per case is +0.05 % against a trade cost of 0.33 %, because the coins' own rise (−0.58 % in the short direction) eats most of the unusual move. The 10-day unusual move of +2.94 % (F2) is about 9 times the cost.
- **F6:** More data is available than this backtest used. It ran on 10 of the 19 coins the idea names, and the data holds daily bars for all 19 over folds A to D, including BTC, ZEC, ADA, LINK, TRX, UNI, AAVE, SOL, INJ, NEAR, SUI, TAO and ONDO.

## Ideas
- `133-03.b1.b1_broken-tested-low-more-coins` (from F1, F4, F6): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 5 days, and the more often that low had held before, the larger the further fall.
- `133-03.b1.b2_broken-tested-low-ten-days` (from F2, F4, F5): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the more often that low had held before, the larger the further fall.
- `133-03.b1.b3_calm-broken-tested-low` (from F3, F4): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 5 days, and the more often that low had held before, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
