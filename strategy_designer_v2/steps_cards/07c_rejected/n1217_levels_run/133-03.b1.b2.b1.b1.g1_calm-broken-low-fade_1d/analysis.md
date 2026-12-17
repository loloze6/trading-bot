---
line: 7.c no effect
backtest: 133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d
idea tested: 133-03.b1.b2.b1.b1.g1_calm-broken-low-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4137 USD
---
## Findings
- **F1:** The tested situation does not wear its edge in the grading. Over the explore windows, the active short's short-side excess 10-day return on the non-overlapping grid is +3.99 % (t 1.94, 47 cases), but it does not grow with the close's height above its 20-day low. The Spearman correlation is 0.026, and the height quartiles give +3.1 %, +5.6 %, +6.4 % and +2.9 % for mean heights of 4 %, 8 %, 14 % and 23 %. This matches step 5's Spearman of -0.032 and its whole-data size of +0.27 % (t 0.29, 431 cases).
- **F2:** What does grade the further fall is the coin's own fall over the 5 days before the bar. Active cases in the most-fallen quartile (mean 5-day return -8.3 %) have a short-side excess of +7.70 % over 10 days (t 2.11, 12 cases). The next quartile (-3.1 %) gives +6.69 % (t 1.25, 12 cases). The flat quartile (-0.4 %) gives -1.52 % (t -0.46, 11 cases).
- **F3:** Counted from the first bar of each entry into the situation, the short-side excess grows with the horizon:
- **F4:** The brief's claim that more tests mean a weaker level does not show in calm markets. Breaking a low tested 1 to 2 times is followed by a 10-day excess of -6.61 % (t -2.82, 37 cases). Breaking one tested 3 to 4 times gives -4.31 % (t -1.39, 13 cases). Being above every tested low gives +1.64 % (t 0.40, 22 cases). So it is the break itself, not the number of tests, that carries the fall.
- **F5:** Part of the active short's excess is the calm regime's own weakness. All calm bars together give a short-side excess of +1.61 % over 10 days (t 1.79, 322 cases) and +3.48 % over 20 days (t 1.82, 161 cases).
- **F6:** The effect is not steady across periods. Active 10-day cases give +1.85 % in w1–w6 (t 0.65, 9 cases), +8.32 % in w7–w12 (t 3.00, 22 cases) and -0.75 % in w13–w18 (t -0.18, 16 cases). Across coins the effect is positive but each coin's t is under 1.3: LTC +2.6 %, XMR +7.2 %, XRP +2.3 %.
- **F7:** Cost is a hurdle as tested. Per case, the total move is -1.3 times the 0.33 % trade cost and the unusual move is 0.8 times that cost. The size per fresh entry in F3 (+3.3 % to +5.6 %) is 10 to 17 times the cost.

## Ideas
- `133-03.b1.b2.b1.b1.g1.c1_calm-break-after-sharp-drop` (from F2, F1, F6): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the more it fell over the past 5 days, the larger the further fall.
- `133-03.b1.b2.b1.b1.g1.c2_calm-broken-low-20-days` (from F3, F2, F7): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 20 days, and the more it fell over the past 5 days, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
