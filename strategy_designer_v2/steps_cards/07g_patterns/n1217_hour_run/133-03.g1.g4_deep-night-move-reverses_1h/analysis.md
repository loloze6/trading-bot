---
line: 7.g patterns
backtest: 133-03.g1.g4_deep-night-move-reverses_1h
idea tested: 133-03.g1.g4_deep-night-move-reverses
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4706 USD
---
## Findings
- **F1:** The fade of the night move grows with its size and clears the 0.31 % cost only in the largest moves. For 4-hour moves read at the 01:00–03:00 UTC closes, the fade over the next 8 hours by quintile of |move / usual 4-hour move| was +1.9, +14.9, +14.7, +22.6 and +50.3 bp (t 0.39, 3.00, 2.91, 4.39, 7.11; 4878 cases each). In the top quintile it was still +46.7 bp over 24 hours (t 3.60), and it was gone at 48 hours (−0.8 bp, t −0.05).
- **F2:** The night fade is not symmetric past 8 hours. Top-quintile night falls rebound +52.8 bp over 8 hours (t 4.47) and +96.0 bp over 24 hours (t 4.94, 2262 cases). Top-quintile night rises fade +48.1 bp over 8 hours (t 5.78) but only +4.0 bp over 24 hours (t 0.23, 2616 cases). With the cases of one day taken together (01:00–02:00 closes, top two quintiles), falls continue by −81.8 bp over 24 hours (t −2.14, 3042 cases) and rises by −24.2 bp (t −0.95).
- **F3:** The night reversal lives where the coin has no lasting trend and is absent in a calm rise.
- **F4:** The night reversal is stable over time and across coins. Top-two-quintile night moves continued negatively over 8 hours in every year from 2016 to 2021 (−28.0 to −69.7 bp). By coin, 8 of 10 coins were negative (ATOM −98.7, CRV −79.0, LTC −52.6 bp); DOGE (+11.4) and TRX (+35.8) were the exceptions.
- **F5:** The tested book cannot pay at its average case size. The total move per case is +0.13 % against a 0.31 % cost (0.4×), with 2.5 trades a day. The result is a Sharpe of −0.81 and a yearly return of −16.2 %, even though the idea is real (slope t 3.12).
- **F6:** Off the theme, moves made in the European-morning busy hours continue rather than reverse.

## Ideas
- `133-03.g1.g4.g1_deep-night-fall-day-rebound` (from F2, F1, F4, F5): A coin's fall over the four hours ending one to two hours after the UTC day turn is followed by a rise over the next 24 hours, larger the larger that fall is compared with the coin's usual four-hour move.
- `133-03.g1.g4.g2_choppy-night-move-day-reversal` (from F3, F1, F5): In a choppy market, a coin's move over the four hours ending one to three hours after the UTC day turn is followed by an opposite move over the next 24 hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g1.g4.g3_european-morning-rise-continues` (from F6): A coin's rise over the four hours ending at 06:00 to 07:00 UTC, when the European session opens, is followed by a further rise over the next 24 hours, larger the larger that rise is compared with the coin's usual four-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
