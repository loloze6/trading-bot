---
line: 7.b inconclusive
backtest: 133-03.g1.g2_calm-day-turn-move-reverses_1h
idea tested: 133-03.g1.g2_calm-day-turn-move-reverses
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3669 USD
---
## Findings
- **F1:** The tested fade is real on the explore half but faint over the whole data. In calm markets, the forecast-weighted excess 8-hour return after the 00:00 UTC bar is +35.8 bp with a per-day t of 3.03 (2,195 cases, 987 days) on windows w1–w18. Step 5's figure on all windows is only +0.07 % with t 1.23, so the windows held back for the check carry little or none of it.
- **F2:** Almost all of the effect is on one side, the fade after a rise (short). After a calm 20:00–24:00 rise the signed excess 8-hour return is +33.2 bp (per-day t 3.16, 1,136 cases, 621 days). After a fall it is only +11.0 bp (t 0.72, 1,075 cases, 571 days).
- **F3:** On the rise side the reversal grows with the size of the rise, as the brief requires. By thirds of the scaled rise it is +18.8 bp (t 1.33), +23.9 bp (t 1.67) and +57.0 bp (t 3.12, 379 cases, 261 days). Pooling both sides, the middle quintiles are flat or negative (−10.5 bp, +11.1 bp), which blurs the grading.
- **F4:** The fade after a rise belongs to calm markets: in agitated markets it is −5.3 bp (t −0.28, 955 cases). Within calm markets it is strongest when the trend is falling (+42.5 bp, t 3.41) and weakest when choppy (+16.3 bp, t 0.99).
- **F5:** The fade after a rise is weaker in later years. By year it is +58 bp (t 2.43) in 2018 and +41 bp (t 3.07) in 2019, then +14 bp (t 0.60) in 2020 and +23 bp (t 1.06) in 2021. By coin it is carried by LTC (+53.9 bp, t 3.56), while ADA (−9.7 bp) and TRX (−28.7 bp) go the other way. Like F1, this points to an effect that thins out in the later data.
- **F6:** The size does not cover the cost on average, but it does in the strongest cases. Step 5's unusual move per case is +0.05 % against a trade cost of 0.31 % (0.2 times the cost), so the pooled two-sided book cannot pay (Sharpe −1.17). The top third of calm rises moves about 57 bp, roughly twice the cost.

## Ideas
- `133-03.g1.g2.b1_calm-day-turn-rise-reverses` (from F2, F3, F4, F6): In a calm market, a coin's rise over the four hours ending at the turn of the UTC day is followed by a fall over the next eight hours, larger the larger that rise is compared with the coin's usual four-hour move.
- `133-03.g1.g2.b2_calm-day-turn-fade-more-coins` (from F1, F5): In a calm market, a coin's move over the four hours ending at the turn of the UTC day is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
