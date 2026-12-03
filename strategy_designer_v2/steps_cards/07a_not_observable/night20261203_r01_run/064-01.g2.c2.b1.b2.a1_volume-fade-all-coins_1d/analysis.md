---
line: 7.a not observable
backtest: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins_1d
idea tested: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4943 USD
---
## Findings
- **F1:** The binding limit is distinct days, not cases. The full test reached 31 cases, above the plan's 30, but they fell on only 15 distinct days against the 30 required. In the explore half the 11 cases fell on 7 distinct days out of 44 full grid days.
- **F2:** The 40-day horizon is long against the windows. Each window holds about 120 to 123 daily bars, so it offers only 3 grid cells (positions 0, 40 and 80). The last cell is often cut short: 39 full cells at position 80 against 48 at positions 0 and 40. That gives 44 distinct full grid days across windows w3 to w18.
- **F3:** Every coin shares one grid per window, and rising agitated states coincide across coins. On a grid day with any coin in rising agitated, a mean of 74 % of the running coins were in it. Adding coins therefore adds cases on the same days rather than new days: days with 5 running coins carried 0.57 cases each, but only 4 of 14 such days had any case.
- **F4:** The situation is rare even before the forecast's side. Rising agitated covers 24 % of all bars and 21 % of full grid cells (29 of 135). Only 38 % of those cells carry a negative forecast, because volume grew in just over a third of them. Grid cases per coin were BTC 3, ETH 3, XMR 2, ZEC 2, XRP 1 and ADA 0.
- **F5:** The regime needs 475 days of history before it can label a bar, and the coins enter late. BTC first shows from w3, ETH from w8, XMR and ZEC from w12, XRP from w13, and ADA in w18 only. Rising agitated grid cells by year were 1, 7, 1, 2, 6 and 12 for 2016 to 2021, with the cases concentrated in w17 (6 of 11).
- **F6:** The outcome varies widely from case to case. The short-direction 40-day excess return has a mean of +30.5 % and a standard deviation of 30.0 % over 11 cases (simple t 3.37 on 7 days). The coins' usual 40-day move is 33 % to 51 % (BTC 32.7 %, ZEC 51.0 %), so the case-to-case spread is about as large as a usual move. The plan's day-clustered measure over all folds put the unusual move at +5.44 % with t 1.05.
- **F7:** No other available data would raise the day count. The test already used all 19 coins and all four folds. Another bar size keeps the same 40-day horizon and the same window lengths, so it gives the same 3 grid days per window. Hourly bars also end in 2025, which is shorter. The number of distinct grid days is fixed by the windows and the horizon: about 2.7 per window. With rising agitated present on only about 41 % of grid days (18 of 44) and a case on about 16 % (7 of 44), the full data gives roughly 15 case days, about half of the 30 the plan needs.

## Ideas
- No ideas: The plan needs at least 30 cases on 30 distinct days, but the tested idea already ran on every available coin and fold and gave 31 cases on only 15 distinct days. No other bar size or coin set adds grid days, because the windows are about four months and the horizon is 40 days, so no available data could give the plan's minimum.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
