---
line: 7.c no effect
backtest: 067-02.b1.g1_choppy-agitated-fall-carries_1d
idea tested: 067-02.b1.g1_choppy-agitated-fall-carries
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5103 USD
---
## Findings
- **F1:** In choppy agitated markets, falls measured in the coin's own swing are not followed by further falls: the graded short product (excess return × stretch) has t 0.40 at 3 days (104 cases), 0.09 at 5 days (63), 0.22 at 10 days (32) and -0.92 at 20 days (15), matching step 5's main-measure t of -0.34 on 64 days.
- **F2:** The largest falls do not reverse either: the bottom fifth of the 20-day stretch is followed by an excess move of +0.3 % over 3 days (t 0.18, 37 cases), +1.9 % over 5 days (t 0.49, 23 cases) and -0.9 % over 10 days (t -0.18, 12 cases). The second fifth is the only one that keeps falling (-5.6 % over 5 days, t -2.71, 22 cases), so the effect is not graded.
- **F3:** What the market did instead in this regime was drift up on every side of the stretch: across all grid cases the excess move is +0.8 % over 3 days (t 1.06, 184 cases, 57 % up), +1.5 % over 10 days (t 0.64, 58 cases) and +8.8 % over 20 days (t 1.22, 26 cases).
- **F4:** The stretch's size bears no relation to what follows. The Spearman correlation of the 20-day stretch with the excess move is 0.10 to 0.12 at 3 to 10 days (p 0.17 to 0.37) and -0.13 at 20 days (p 0.52). The distance from the 20-day average, the 5-day stretch and the depth under the 20-day high give the same picture, with |rho| at most 0.22 and every p above 0.27.
- **F5:** Where falls did carry is scattered and thin. After a fall, the 10-day excess move is negative on BTC (-2.1 %, 7 cases), ZEC (-4.9 %, t -1.60, 10 cases) and in 2019 (-10.9 %, t -2.11, 3 cases), but positive on LTC (+5.3 %, 8 cases) and in 2017 (+30.5 %, 3 cases). No coin or year holds enough cases to carry a short.
- **F6:** The regime's age splits the drift: cases in the first 10 days of a choppy agitated period gave -2.6 % excess over 10 days (t -0.95, 22 cases), and cases after 31 to 60 days gave +13.5 % (t 1.10, 8 cases). This concerns the regime's age, not the stretch, and both t-statistics are under 2.

## Ideas
- No ideas: In choppy agitated markets the stretch from the recent average, whether measured over 20 days, from the 20-day average or under the 20-day high, is followed by neither a graded further fall nor a graded return (F1, F2, F4); the market only drifted up whatever the stretch (F3), so the theme's effect is not in the data for a short trader.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
