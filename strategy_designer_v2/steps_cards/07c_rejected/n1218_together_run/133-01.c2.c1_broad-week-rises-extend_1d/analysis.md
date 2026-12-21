---
line: 7.c no effect
backtest: 133-01.c2.c1_broad-week-rises-extend_1d
idea tested: 133-01.c2.c1_broad-week-rises-extend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4169 USD
---
## Findings
- **F1:** The tested situation shows no further rise at any horizon. A coin up over 5 days with more than half the other coins up has an excess return over its drift of +0.15 % over 2 days (t 0.38, 1196 cases, 331 days), +1.39 % over 5 days (t 0.88, 474 cases), +1.43 % over 10 days (t 0.54, 195 cases) and -2.95 % over 20 days (t -0.53, 75 cases). This matches step 5's unusual move of -0.43 % (t -0.51, 411 days).
- **F2:** The brief's contrast is not there. The slope of continuation on the share of coins moving against the coin is flat for every lookback and horizon tested: -0.025 (t -1.55, 1238 cases) for 3 days over 3 days, -0.0012 (t -0.04, 726 cases) for 5 days over 5 days, and +0.0022 (t 0.04, 343 cases) for 5 days over 10 days.
- **F3:** Broad moves do not revert either. Over 10 days, continuation after a broad 5-day move is +1.98 % for falls (t 0.75, 250 cases) and +1.69 % for rises (t 1.02, 178 cases), so slightly the wrong sign for the brief and not distinguishable from zero.
- **F4:** Lone moves do not reliably continue. Coins whose 5-day move had fewer than a third of the others with them continue by +7.8 % for falls (t 1.82, 40 cases, 31 days) and +5.2 % for rises (t 1.00, 41 cases) over 10 days, but only +1.7 % and -0.3 % over 2 days. Over 5 days, "alone" moves (more than 80 % of the others against) show -0.35 % (t -0.14, 52 cases).
- **F5:** Where the tested 10-day effect looks positive, it rests on thin, scattered pieces. By trend it is falling +3.6 % (t 1.53, 60 cases), rising +3.1 % (t 0.51) and choppy -1.8 % (t -0.77). By coin, CRV is -18.6 % (t -2.87, 8 cases) and GRT is +12.8 % (6 cases), with no year above t 0.9. No regime or coin carries a stable effect.
- **F6:** The largest lone moves look like they carry on, but the evidence is too thin to act on. The top third by size of 5-day moves made against most other coins continues +12.9 % over 10 days (t 1.52, 19 cases, 12 days), against +1.1 % for the smallest third (t 0.28). With so few cases this cannot be told from noise.

## Ideas
- No ideas: The theme's effect is not in the data. Broad 5-day moves neither revert nor continue (F1, F3), the share of coins moving with a coin does not change what follows at any lookback or horizon (F2), and lone moves show continuation only in small, unsure groups (F4, F6) that do not support a trade.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
