---
line: 7.g patterns
backtest: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d
idea tested: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4832 USD
---
## Findings
- **F1:** The tested idea's gain is in agitated markets only: on the book's position days the next-day excess return is +1.82 % (t 3.81, 420 cases, 271 days) when the coin is agitated, against +0.12 % (t 0.36, 416 cases, 300 days) when it is calm.
- **F2:** The split in F1 holds within every trend. Agitated gives choppy +2.42 % (t 2.49, 79 days), falling +2.10 % (t 3.09, 45 days) and rising +1.56 % (t 2.60, 190 days). Calm gives choppy +0.48 % (t 0.90), falling +0.16 % (t 0.42) and rising −0.50 % (t −0.63).
- **F3:** In agitated markets the move grows with the forecast. Positions with forecast above 10 earn +3.08 % next day (t 4.29, 198 cases, 135 days), against −0.04 % at 5–10 and +1.03 % at 2–5. The calm counterpart above 10 earns only +0.14 % (t 0.28, 218 cases, 164 days). The agitated gain is positive in 4 of 5 years: 2019 +1.43 % (t 2.47), 2020 +1.72 % (t 2.73) and 2021 +2.23 % (t 2.66); 2018 is −0.84 % on 17 cases.
- **F4:** On broad down days the bounce follows the market's fall, not the coin's lag. After market falls beyond −1z, the most lagging coins earn +2.66 % next day (t 1.89, 30 cases), mid-ranked coins +1.93 % (t 1.41) and leaders +0.54 % (t 0.48), all with t under 2. Across all bars, market falls beyond −2z are followed by +2.09 % (t 2.38, 274 cases, 56 days).
- **F5:** In falling-trend coins, a broad market rally day is followed by the coin falling the next day.
- **F6:** The fade in F5 is consistent but weaker in agitated markets and over two days.
- **F7:** Coins leading a broad rally day carry on only in rising markets.

## Ideas
- `133-06.b2.b1.b3.g1_agitated-crash-laggard-bounce` (from F1, F2, F3, F4): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next day. The rise grows steeply with the size of the other coins' fall.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-06.b2.b1.b3.g2_falling-market-rally-day-fade` (from F5, F6): In a falling market, after a day on which the other coins of its market rose sharply together, the coin falls over the next day. The fall is larger the larger the other coins' one-day rise was against its usual size.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
