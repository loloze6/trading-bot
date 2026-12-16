---
line: 7.e profitable but not proven
backtest: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift_1d
idea tested: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4639 USD
---
## Findings
- **F1:** The book earns almost entirely on the day after heavy-volume up days: in the rising calm regime, coin-days following an up day with volume above its 30-day mean carry 96 % of the book's gain (242 coin-days, mean position 0.90, coin's next-day return +142 bps), against +7 % after light up days (460 coin-days, position 0.21, +25 bps) and −3 % after down days (562 coin-days).
- **F2:** The effect lives at a 1-day horizon, which the plan's 3-day grid diluted: heavy-volume up days in rising calm are followed by a next-day excess return of +1.09 % (t 2.67, 242 cases on 198 days), but only +1.10 % over 3 days (t 1.10, 85 cases on 69 days); over 5 days the excess is +7.68 % (t 2.21, 40 cases on 36 days), and light-volume up days do worse than the drift (1 day −0.30 %, t −1.13; 3 days −0.96 %, t −1.13).
- **F3:** At 1 day the lift grows with the volume excess: excess 0 to 0.5 gives +0.06 % (t 0.15, 115 cases), 0.5 to 1 gives +2.30 % (t 2.44, 55 cases), above 1 gives +1.81 % (t 2.01, 72 cases); the next-day lift is the volume-burst-next-day-lift idea the map already holds (126-02.e3.e1.e2.e1).
- **F4:** Among heavy-volume up days, the size of the up day adds to the lift rather than being controlled away: up days above the median move are followed by +1.60 % the next day (t 2.31, 121 cases) against +0.58 % (t 1.40, 121) for smaller ones, and by +13.4 % over 5 days (t 2.04, 20 cases) against +1.97 % (t 1.17, 20); this explains why the plan's regression on volume while controlling for the day's move came out at −0.37.
- **F5:** Within the heavy-volume cases, volume alone grades the move weakly: the rank correlation of the volume excess with the excess return is 0.08 at 1 day and 0.13 at 5 days.
- **F6:** The book's gain is concentrated, and about a third of it is the market's rise:

## Ideas
- `126-02.e3.e1.e2.e2.e1_volume-backed-big-up-day` (from F4, F2, F5, F1): In a rising, calm market, the larger an up day's rise multiplied by its volume excess over the coin's own 30-day average, the larger the coin's rise over the next 5 days.
- `126-02.e3.e1.e2.e2.e2_volume-burst-five-day-lift` (from F2, F3, F1): In a rising, calm market, the heavier an up day's volume against the coin's own 30-day average, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
