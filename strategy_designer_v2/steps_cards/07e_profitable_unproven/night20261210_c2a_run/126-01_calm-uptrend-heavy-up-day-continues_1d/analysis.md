---
line: 7.e profitable but not proven
backtest: 126-01_calm-uptrend-heavy-up-day-continues_1d
idea tested: 126-01_calm-uptrend-heavy-up-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6260 USD
---
## Findings
- **F1:** The book's gain does not rest on the idea. ETH alone carries 1.95 of the 2.53 summed coin-day book return in rising calm. Without ETH the daily book has a Sharpe of 0.96 (t 1.07, 458 days), against 2.35 (t 3.05, 614 days) with it.
- **F2:** One window and one year carry much of the rest. 2017 (window w4) gives 1.28 of the 2.53 total. Without 2017 the book's Sharpe falls to 1.29 (t 1.56), and without both ETH and 2017 to 0.98 (t 1.09). The 10 best coin-days alone sum to 1.75 of the 2.53.
- **F3:** The market's own rise explains about a third of the book. Of its mean 0.232 % per coin-day in rising calm, 0.083 % is the position times the coin's mean daily return and 0.149 % is timing. In-position coin-days earned a next-day coin move of 0.74 %, against 0.07 % on rising-calm days out of a position.
- **F4:** The volume burst is not graded in rising calm. Among up days on the 5-day grid, the Spearman correlation of the volume ratio with the 5-day excess return is 0.07 (p 0.55, 74 cases), and at 10 days it is 0.03 (p 0.87, 30 cases). The 5-day volume quartiles give +0.1 %, +0.2 % and -0.5 %, then +7.9 % with t 1.40 on only 20 cases.
- **F5:** The size of the up day against the coin's own 30-day swing is graded in rising calm.
- **F6:** The swing-scaled day return grades less outside rising calm. At 5 days its Spearman correlation is 0.08 in rising agitated (p 0.23, 251 cases), -0.10 in choppy calm (p 0.26) and 0.11 in falling calm (p 0.08). The 20-day return also grades up days in rising calm (Spearman 0.24, p 0.038 at 5 days), so the effect looks like rise continuation in a calm uptrend. The regime map already holds 25 rising-calm long books of that family (for example "steady rise five day continuation", "rising market range scaled continuation").
- **F7:** In rising calm, light-volume up days (volume under the 30-day mean) are followed by an excess return of -1.9 % over 3 days (t -2.24, 91 cases) and -0.5 % over the next day (t -1.82, 288 cases). Heavy-volume up days show +0.9 % over 3 days (t 0.75, 69 cases) and +0.9 % over the next day (t 1.84, 170 cases).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `126-01.e1_calm-uptrend-strong-day-continues` (from F5, F6, F4, F1): In a rising, calm market, an up day that is large against the coin's own 30-day swing of daily returns is followed by a further rise over the next 5 days. The larger that day's return relative to the swing, the larger the rise.
- `126-01.e2_calm-uptrend-thin-up-day-fades` (from F7): In a rising, calm market, an up day traded on volume below the coin's own 30-day average is followed by a fall over the next 3 days. The lighter that day's volume against the average, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
