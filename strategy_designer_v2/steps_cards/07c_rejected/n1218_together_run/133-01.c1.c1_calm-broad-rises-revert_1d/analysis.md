---
line: 7.c no effect
backtest: 133-01.c1.c1_calm-broad-rises-revert_1d
idea tested: 133-01.c1.c1_calm-broad-rises-revert
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4193 USD
---
## Findings
- **F1:** The tested situation shows no giveback. In calm bars where the coin rose over 3 days and most other coins rose too, the unusual 5-day move in the short direction is -0.27 % per case (t -0.51, 1453 cases on 408 days). That is -0.016 of the coin's usual 5-day move (11.9 %), and the move adds to the -0.50 % normal drift against the short, so the total move is -0.77 %, against a trade cost of 0.33 %. The book's Sharpe is -0.56 and its yearly return -21.7 %.
- **F2:** The giveback does not grow with breadth, so the idea's grading is not in the data. Among calm 3-day rises on the 5-day grid, the coin's unusual 5-day move is +1.37 % (25 cases) when 50 to 75 % of the other coins rose with it, -6.87 % (13 cases) at 75 to 90 %, and -1.29 % (96 cases) at 90 to 100 %. Step 5's top-half minus bottom-half check is -0.40 % and fails.
- **F3:** The calm broad-rise result changes sign from year to year and from coin to coin. By year the unusual 5-day move is -2.36 % (2018), +0.38 % (2019), +2.32 % (2020) and -5.28 % (2021). By coin it is -2.02 % (BCH, 34 cases), -1.60 % (LTC, 39) and +0.70 % (XMR, 43).
- **F4:** When breadth is counted over at least 3 other coins, calm broad rises give back +2.58 % unusual over 5 days in the short direction (t 1.25, 70 cases on only 22 days). Over 3 days (t -0.18) and 10 days (t -0.12) there is no giveback. A trader cannot use a giveback that appears at one horizon only, on 22 days.
- **F5:** The market did the opposite of the theory on the falling side in calm bars. A coin that fell over 3 days while most other coins fell kept falling beyond its drift: +2.55 % over 5 days (t 2.01, 145 cases, 65 days) and +6.20 % over 10 days (t 2.79, 75 cases, 32 days). This rests mostly on windows with fewer than 3 other coins to count. With at least 3 other coins, the 5-day continuation by breadth bin runs from -1.31 % to +0.75 %, all with |t| < 0.8 (69 cases), and it is negative in w18 (-1.32 %, 36 cases).
- **F6:** Lone moves did not carry on in calm bars either. A coin that rose over 3 days while most other coins did not gave back 1.56 % unusual over the next 3 days (t -2.44, 155 cases, 130 days). At 5 days the giveback has faded to -0.44 % (t -0.40), and in agitated bars lone rises continued by +2.21 % over 3 days (t 1.41, 85 cases).

## Ideas
- `133-01.c1.c1.c1_calm-lone-rises-fade` (from F6, F1): In a calm market, when a coin has risen over the last 3 days while most of the run's other coins fell or stayed split, it gives back part of that rise over the next 3 days. The giveback is larger the smaller the share of other coins that rose alongside it.
- `133-01.c1.c1.c2_calm-broad-falls-continue` (from F5): In a calm market, when a coin has fallen over the last 3 days while most of the run's other coins fell with it, it keeps falling over the next 10 days. The further fall is larger the larger the share of other coins that fell alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
