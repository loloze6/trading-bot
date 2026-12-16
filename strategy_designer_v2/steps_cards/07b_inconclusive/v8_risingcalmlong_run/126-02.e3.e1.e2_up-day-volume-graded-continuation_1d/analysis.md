---
line: 7.b inconclusive
backtest: 126-02.e3.e1.e2_up-day-volume-graded-continuation_1d
idea tested: 126-02.e3.e1.e2_up-day-volume-graded-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2473 USD
---
## Findings
- **F1:** The effect is graded on the predicted side across the whole range of volume. Over the explore half's up days in rising calm (one per 5-day grid cell, 229 cases), the excess 5-day return rises steadily by volume-ratio quintile: -2.6 % (t -1.76), +0.7 %, +1.6 %, +2.3 %, then +7.3 % (t 2.14, 46 cases) in the heaviest quintile (ratio 1.97). The Spearman correlation of ratio and 5-day excess return is 0.18 (p 0.007).
- **F2:** The result is on the idea's side but short of the bar. Step 5's main measure is +2.15 % with Welch t 2.28, which meets the confirm rule, but the supporting check is +1.70 % with t 1.81 over 250 case days. In the explore half, heavy minus light up days is likewise positive but under 2 (Welch t 1.76). The size is 0.137 of a usual move and the total move is 8.4 times a trade's cost, so the problem is evidence, not size.
- **F3:** The cases are thin and concentrated in a few coins. In the explore half only 7 coins ran and rising-calm up days come almost entirely from BTC (83 cases), ETH (80), XRP (24), ZEC (21) and BCH (17). ATOM and DOGE have 1 to 3 cases each. BTC's heavy-volume cases show almost nothing (+0.3 %, t 0.29, 33 cases), against ETH's +7.1 % (t 1.54, 25) and XRP's +16.4 % (t 1.30, 8).
- **F4:** The effect varies by period, which drowns the t on this many cases. Heavy-volume up days earn +26.8 % over 5 days in 2017 (t 2.16, 7 cases) and +5.0 % in 2020 (t 1.65, 33). They earn -3.9 % in 2019 (t -2.29, 6) and +0.3 % in 2021 (16). The light-volume days show the same year pattern (2017 +12.6 %, 2019 -3.5 %), so part of what the test sees is the market's own moves in those years.
- **F5:** The strongest cases carry the effect. Among heavy-volume up days, those in the largest third of the day's rise earn +9.0 % over 5 days (t 2.19, 38 cases), against +0.2 % and +0.3 % for the smaller two thirds (15 and 22 cases).
- **F6:** More data is available than the test used. The backtest ran 12 coins, of which only 7 have rising-calm days in the explore half. The data holds 19 coins on 1d bars in folds A to D, including LTC, XMR, ADA, LINK, TRX, UNI, AAVE, SOL, AVAX, NEAR, INJ, SUI, TAO and ONDO, which add rising-calm periods and cases.

## Ideas
- `126-02.e3.e1.e2.b1_volume-burst-all-coins` (from F1, F2, F3, F6): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
