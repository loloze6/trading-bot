---
line: 7.g patterns
backtest: 098-02.g2.b2_big-rise-strong-close-fade_1d
idea tested: 098-02.g2.b2_big-rise-strong-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4112 USD
---
## Findings
- **F1:** In rising calm cells on a 2-day grid (391 cells with a known close location), the short-signed 2-day excess return rises with where the day closed in its range (slope 346 bps per unit of close location, t 3.35, n 391), but the slope comes from the low end: low-close tercile -134 bps (t -1.85, 87 days), middle +13 bps (t 0.24), high-close tercile +51 bps (t 1.10, 97 days). Low closes rebound; high closes give back almost nothing, which is the faint high end the brief warned of.
- **F2:** The tested situation itself does not pay. In the high-close and big-up-day cell, the short-signed excess is +103 bps (t 1.87, 66 days). The backtest's own cases show -0.02 % unusual move (t -0.05, 226 days, strength 0.006) and a total move of -0.30 %, which is -1.0 times the 0.30 % cost of a trade.
- **F3:** The high-close give-back does not point the same way across samples. The high tercile is negative in w15 (-93 bps) and ADA (-26 bps), and its 3-day reading is +70 bps (t 1.07). No horizon from 1 to 3 days reaches t 2 on the short side.
- **F4:** The other angles that stand out are long-side, not short. Days with the widest range (top fifth, range at least 1.44 times its 20-day mean) are followed by a 2-day rise of 163 bps over drift (t -2.19, 79 cells). The top fifth of volume is followed by +125 bps (t -1.92). The top quarter of 5-day scaled runs is followed by +287 bps over 5 days (t -2.57, 39 cells). Closes within 3.3 % of the 20-day high are followed by +263 bps over 5 days (t -2.38). This continuation near highs is what the map already holds in rising calm long (058-03, 034-01).
- **F5:** The only short-side reading with t above 2 is Sunday: +166 bps of 2-day short excess (t 2.30, 64 cells). It comes from about 40 angles looked at (several cuts each of close location, day return, 5- and 20-day runs, distance from high, volume, range, swing ratio, wick, body, weekday, window and coin), so it does not stand out from chance.

## Ideas
- No ideas: In rising calm markets no short-side pattern stands out from chance across about 40 angles (the best is Sunday at t 2.30, and the tested strong-close fade shows a t of -0.05 in its own cases). The gradient by close location lives in rebounds after low closes, and the other strong patterns (wide-range days, high volume, runs near the 20-day high) point long, where the map already holds continuation books.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
