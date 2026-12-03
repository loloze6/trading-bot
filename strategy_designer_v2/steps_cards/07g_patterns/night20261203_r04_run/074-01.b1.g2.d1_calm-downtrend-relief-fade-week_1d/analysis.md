---
line: 7.g patterns
backtest: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d
idea tested: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5973 USD
---
## Findings
- **F1:** In falling calm bars, the coin's 3-day return measured in usual daily moves predicts its next 5-day return in the same direction. On all 771 falling-calm bars the slope is +65 bp per usual move (t 3.56, day-clustered, 423 days), and the 2-day and 4-day versions agree (+63 bp t 2.93; +59 bp t 3.69).
- **F2:** On non-overlapping 5-day grids the falling-calm slope is positive on 4 of 5 offsets: +93 bp (t 2.98, 156 cases, 86 days), +117 bp (t 4.20, 159 cases), +42 bp (t 1.04), +58 bp (t 1.32), with one at −21 bp (t −0.40). On the offset-0 grid, the quarter of bars with the deepest 3-day fall (median −2.6 usual moves) is followed by a 5-day move of −3.98 % (t −2.49, 39 cases), while the other three quarters average +0.5 % to +1.3 %.
- **F3:** Inside the falling-calm cases, a deeper fall goes with a larger fall after it. Restricted to grid cases whose 3-day return is negative, the 5-day return falls 115 bp per extra usual move of depth (t −2.46, 85 cases).
- **F4:** Across all falling-calm bars, the 3-day return grades the next 3 days monotonically by quartile: −1.13 %, −0.53 %, +0.16 %, +1.14 % (about 195 bars each).
- **F5:** The deepest-fall quarter's 5-day move net of the coins' normal drift (+1.49 %) is negative in the years with most cases: 2018 −5.5 % (113 bars), 2019 −2.5 % (53), 2021 −0.9 % (12). It is also negative on BTC (−2.8 %, 66 bars), LTC (−4.1 %, 102) and XMR (−3.6 %, 25). It reverses in 2020 (+8.2 %, 9 bars) and in w13 (+11.6 %, 6 bars). The evidence rests mainly on w8, w9 and w12 (−4.2 %, −6.7 %, −2.7 %).
- **F6:** The effect is specific to falling calm. In falling agitated the same slope is not distinguishable from zero on any grid offset (from −58 bp t −1.02 to +76 bp t 1.53, about 80 cases each). In choppy calm it is weak (t 0.27 to 1.19). In rising calm it is positive but weaker (t 1.0 to 2.2), and there the long side is already held by continuation ideas on the map.
- **F7:** Longer and other horizons carry no information here. The 10-day return in usual moves does not rank the 5-day move (Spearman 0.01, 156 grid cases), so the effect is a short 2-to-4-day leg, not the depth of the whole decline. Volume, volatility change, the close's distance to the high and the day's range also show nothing (Spearman between −0.06 and +0.002, every quintile |t| < 1.9).
- **F8:** The brief's situation, the first up day after a run of down days in falling calm, is not followed by a fall that grows with the run. The next-day return is −1.34 % after a 2-day run (t −2.56, 58 cases), but +0.94 % after 3 days (t 1.22) and −1.15 % after 4 or more (t −1.27). Over 5 days, up days after runs of 0 or 1 down days are followed by rises (+1.6 % t 2.33; +1.9 % t 2.68). This matches the tested book's no-effect verdict (+0.08 % unusual move, t 0.18, 986 cases).
- **F9:** The size covers the cost of a trade. The deepest-fall quarter's 5-day move of about −4 % (F2), against the drift-adjusted −2.5 % to −5.5 % in its main years (F5), is roughly 8 to 12 times the 0.32 % cost of a trade. The tested idea's total move of −0.31 % was below that cost.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `074-01.b1.g2.d1.g1_calm-downtrend-short-leg-continuation` (from F1, F2, F3, F4, F5, F6, F7, F9): In a falling, calm market, the deeper a coin's fall over the last three days, measured against its mean absolute daily move over the last 30 days, the further its close falls over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
