---
line: 7.c no effect
backtest: 058-03.b1.d1_calm-rise-moderate-stretch_1d
idea tested: 058-03.b1.d1_calm-rise-moderate-stretch
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5277 USD
---
## Findings
- **F1:** In rising calm markets the test's predicted giveback at an extreme stretch is not there; the market keeps rising instead. The 36 grid cases the strategy held short (stretch beyond 1.5 times usual) were followed by a mean 5-day excess return of +5.34 %, and step 5 measured +2.77 % on its 96 extreme cases. This is why the hump-shaped forecast had a t of -1.02 in its own direction.
- **F2:** The relation is monotonic, not humped. Mean 5-day excess return by quintile of the standardised distance above the 20-day average is -2.39 %, +0.44 %, +1.59 %, +0.68 % and +7.19 % (top quintile t 2.03, 26 cases). By bin above the average it is +0.08 % (z 0–0.5), +2.13 %, +3.32 %, -0.23 %, +4.02 % and +12.44 % (z above 3, 9 cases).
- **F3:** Going long whenever the close is above its average, weighted by the capped standardised distance, earns more than going long flat. Over 5 days the weighted bet earns +4.37 % per case against +2.71 % unweighted (97 cases on 60 days; day-pooled t 1.97 against 1.90). Over 10 days it earns +7.90 % (t 1.51, 45 cases on 28 days).
- **F4:** The effect lengthens with the horizon. The top quintile's excess is +0.95 % at 1 day (t 2.14), +2.73 % at 3 days, +7.19 % at 5 days and +13.55 % at 10 days. Above the average the 5-day mean is +2.71 % (t 2.06) against -1.54 % below it.
- **F5:** The rank relation between distance and 5-day excess return is positive on 4 of 5 coins: BTC rho 0.29 (p 0.03, 55 cases), ETH 0.17, XMR 0.16, XRP 0.70 (p 0.008), with ZEC at -0.05.
- **F6:** The gain is concentrated in time. Window w15 averages +9.79 % (19 cases) and w14 +1.66 % (36). By year it is 2020 +3.95 % (57 cases), 2021 +2.30 %, 2016 +1.10 % and 2019 -2.61 % (7 cases). The finding rests on few independent days and needs the check half.
- **F7:** The rising calm regime is a narrow slice of the data: 752 coin-days in the explore half, and 13 % of the coins' days in step 6. The behaviour is comparable in rising agitated markets, where the top two quintiles return +4.28 % and +2.55 % over 5 days. There is no sign of the brief's giveback in either regime.
- **F8:** The size is ample against cost. The top-quintile 5-day excess move of +7.19 % is about 25 times the 0.29 % cost of a trade. The tested book lost because its short leg sat exactly where the largest rises came, not because the move was too small.

## Ideas
- `058-03.b1.d1.c1_calm-stretch-keeps-rising` (from F1, F2, F3, F5, F8): In a rising, calm market, the further a coin's close stands above its 20-day average price, judged against the coin's own usual distance, the more the coin rises over the next 5 days.
- `058-03.b1.d1.c2_calm-stretch-ten-day-continuation` (from F2, F3, F4, F8): In a rising, calm market, the further a coin's close stands above its 20-day average price, judged against the coin's own usual distance, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
