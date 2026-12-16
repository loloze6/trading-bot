---
line: 7.e profitable but not proven
backtest: 133-01.e2_up-volume-share-ten-days_1d
idea tested: 133-01.e2_up-volume-share-ten-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5652 USD
---
## Findings
- **F1:** About 61 % of the book's gain on its regime days comes from the market's own rise, not from timing: on 1264 in-regime coin-days the book earns 35.7 bps a day, of which 21.7 bps is its mean position (0.67) times the coins' mean daily return and 14.0 bps is timing, while holding the coins on the same days earned 49.8 bps a day.
- **F2:** The gain rests on two coins and a few days: BTC (1.84) and ETH (1.96) give 84 % of the summed coin-day gain of 4.52; BCH (-0.13) and DOGE (-0.10) lose; the best 30 of 1264 coin-days give 3.55 of the 4.52.
- **F3:** The raw up-volume share adds nothing once the price's own path is known: at 10 days its slope has t 0.65 (98 cases) alongside the 20-day return and the 20-day swing, at 1 day t 1.07 (1048 cases), and it correlates 0.72 with the 20-day return; its own top-minus-bottom-tercile t is only 0.85 to 1.32 at every horizon from 1 to 20 days.
- **F4:** Inside rising calm, the coin's own recent swing is the one variable that grades the move at every horizon, in the opposite direction: by 20-day daily swing, the bottom tercile beats the top over 10 days (+2.68 % against -3.42 % excess, Spearman rho -0.34, 98 cases) and over 20 days (+7.72 % against -6.35 %, rho -0.39, 47 cases); its joint-regression t is -1.67 at 10 days and -1.69 at 20 days, the largest of the three variables.
- **F5:** The book's sizing loads on that quietness: the volatility target keeps BTC, the quietest coin, at a mean position of 1.01 against 0.30 to 0.55 for the other coins. On the daily grid the high up-share tercile holds 0.92 against 0.45 for the low one and captures 2.30 of the 4.52 gain. This links the book's timing to low swing and to the recent rise the share mirrors, more than to the volume lean.
- **F6:** The recent 20-day return predicts the next 1 to 3 days better than the volume share does (top-minus-bottom t 2.18 at 1 day on 1048 cases, 2.35 at 3 days on 337 cases). This is rise continuation, which the regime map already holds many times in rising calm long (058-03, 107-03, 063-01): it is not a discovery.

## Ideas
- `133-01.e2.e1_quietest-coins-rise-most` (from F4, F5, F3, F1): In a rising calm market, the quieter a coin's daily swings have been over its last 20 days, the more its price rises over the next 10 to 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
