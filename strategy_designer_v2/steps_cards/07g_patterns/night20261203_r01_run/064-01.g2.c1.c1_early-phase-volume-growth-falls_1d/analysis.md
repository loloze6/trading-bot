---
line: 7.g patterns
backtest: 064-01.g2.c1.c1_early-phase-volume-growth-falls_1d
idea tested: 064-01.g2.c1.c1_early-phase-volume-growth-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6342 USD
---
## Findings
- **F1:** The tested split by phase finds nothing. Inside rising agitated, the short product on 30-day volume growth (my recomputation on the 10-day grid) is 0.104 with day-clustered t 1.21 (19 cases, 15 days) on the first 42 days of the phase, and 0.069 with t 0.78 (39 cases, 25 days) later. Neither can be told from 0, and the two do not differ, which matches step 5's t of -0.12 over 173 cases.
- **F2:** Over the whole rising agitated regime, 30-day volume growth leans the way the brief says but is not sure. Spearman with the 10-day excess return is -0.18 (58 cases, p 0.19), and the short product has a day-clustered t of 1.52 (36 days); on the 5-day grid it is -0.14 with t 1.54 (121 cases, 73 days). In rising calm the short product is -0.005 (t -0.21, 58 cases).
- **F3:** The volume lean in F2 is not stable, so it gives no short to trade. Its 5-day Spearman is +0.13 on BTC (59 cases), the coin with the most cases, against -0.17 to -0.41 on ETH, XMR, XRP and ZEC (13 to 18 cases each). By year it is +0.22 in 2017 (35 cases) and -0.30 in 2021 (57 cases). It is -0.32 in windows w14 to w18 (t -3.38, 71 cases) but +0.18 in w13 and earlier (50 cases).
- **F4:** In phases older than 90 days the sign reverses: 5-day short product -0.075, t -3.18. This rests on 16 cases over 15 days, read among more than 15 subsets, so it does not stand out from chance.
- **F5:** In rising agitated, distance below the 20-day high is the strongest pattern for shorts: coins further below it do worse. Its Spearman with the 10-day excess return is 0.18 (114 cases, slope t 2.40); on the 5-day grid it is 0.155 (231 cases, t 2.97). It is just as strong in rising calm (0.34, 84 cases, t 2.93). This is the nearness-to-high effect the map already holds for rising agitated shorts (034-01, 034-01.b1), so it is not a discovery.
- **F6:** The other angles are within chance given that I read about 40 subsets and features:
- **F7:** The idea's size is below the cost of a trade, so no change of holding or threshold rescues this book. Per case the total move is -0.39 % against a cost of 0.29 % (unusual move -0.70 %, t -0.58, 124 days). The book has Sharpe -0.53 and returns -29.1 % a year over 4.25 years.

## Ideas
- No ideas: In rising agitated markets on the short side, nothing new stands out after this many angles. The volume-growth lean is weak (t about 1.5) and changes sign between BTC and the other coins and between years. The phase-age split and the weekday and next-day patterns are within chance. The one clear pattern, distance below the 20-day high, is a nearness-to-high effect the map already holds for rising agitated shorts.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
