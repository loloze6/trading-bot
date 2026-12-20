---
line: 7.g patterns
backtest: 134-01_absolute-shock-next-day-premium_1d
idea tested: 134-01_absolute-shock-next-day-premium
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4578 USD
---
## Findings
- **F1:** The idea is real but too small to pay: per case its unusual move is +0.00 % (t 0.01, 2879 days, 9631 cases) and its total move is +0.17 %, which is 0.6 times the 0.28 % a trade costs, so no holding, sizing or threshold change makes this 1-day book pay.
- **F2:** A day's volume against its previous 20-day mean predicts the next day's excess return regardless of the day's direction: the slope on the log of that ratio is +0.0046 with t 2.88 (10193 coin-days, 1994 days), while the same volume signed by the day's return gives t 0.40.
- **F3:** The shock premium leans on |z| in 9 of 10 regime groups (slopes +0.0027 to +0.012) but not in falling calm (slope -0.0009, t -0.50), where up shocks of z ≥ 1.5 are followed by -1.49 % next-day excess (t -2.71, 86 cases, 57 days); this is the relief fade the map already holds in falling calm short (074-01.b1.g2 and others).
- **F4:** In rising calm, up shocks of z ≥ 1.5 are followed by +2.02 % next-day excess (t 2.22, 80 cases, 69 days), a rise continuation that the 27 rising calm long strategies already hold.
- **F5:** Close location reverses the next day: the slope of next-day excess on signed close position times range surprise is -0.0050 (t -2.58, 10190 coin-days); for down days, close near the low times |z| gives slope +0.0082 (t 2.26). That down-day result rests on 2020 alone (t 3.22; other years t 0.13 to 1.03), and on a 2-day grid it is only t 1.42; it repeats the wide-day low-close rebounds the map already holds.
- **F6:** Weekday (largest |t| 1.33), the 20-day swing quartile (top quartile +0.37 %, t 1.33) and the signed day move (slope t -0.002) show nothing that stands out.
- **F7:** The book is mostly a volatility-scaled long of its coins: its daily return correlates 0.85 with the coins' mean return, and on its worst 2 % of days it lost -4.83 % while the coins fell -11.85% (best 2 %: +5.84 % against +13.73 %).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-01.g1_volume-surprise-next-day-premium` (from F2, F1): The larger a day's traded volume against the coin's average daily volume over the previous 20 days, the larger the coin's rise over the next day, whichever way that day's price moved.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
