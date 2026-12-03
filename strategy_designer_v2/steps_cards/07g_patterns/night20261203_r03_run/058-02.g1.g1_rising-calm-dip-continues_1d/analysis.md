---
line: 7.g patterns
backtest: 058-02.g1.g1_rising-calm-dip-continues_1d
idea tested: 058-02.g1.g1_rising-calm-dip-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5751 USD
---
## Findings
- **F1:** In rising calm bars, where the close sat in its day's range predicts the next 2 days, against the idea's sign. Closes near the day's high (top fifth, mean position 0.93) were followed by an excess 2-day return of -1.09 % (t -1.84, 68 days), and closes near the low (bottom fifth, 0.20) by +1.32 % (t 1.43, 61 days). The fall is monotone across the five fifths (+1.32, +1.19, +0.41, -0.76, -1.09 %), and a short graded by the close's position earns 0.28 % per case with t 2.79 (268 days).
- **F2:** The F1 link points the same way in every year and every coin, with Spearman rho between close position and excess 2-day return of:
- **F3:** F1 holds only at short horizons. The same rho is -0.09 at 1 day (p 0.005, 924 cases), -0.17 at 2 days (p 0.0003), and fades to -0.10 at 10 days (p 0.35). The top-fifth fall of 1.09 % over 2 days is about 3.6 times the 0.30 % cost of a trade, but it is measured against the coin's all-window drift, not the higher drift of rising calm.
- **F4:** The tested dip does not continue at the tested 5-day horizon, so the book's loss is drift, not signal.
- **F5:** At a 10-day horizon the dip side looks stronger, but rests on few days. The deepest fifth below the 20-day high (-4.1 usual daily moves) was followed by an excess 10-day return of -8.58 % (t -3.32), and the shallowest fifth by +5.03 % (t 2.68). The graded t is 2.06 and rho is +0.34 (p 0.003). This rests on only 12-13 days per fifth (42 days in all), with rho +0.35 in 2020 and +0.43 for ETH.

## Ideas
- `058-02.g1.g1.g2_deep-calm-pullback-slides-further` (from F5, F4): In a rising, calm market, the further a coin's close sits below its highest close of the past 20 days, measured against its usual daily swing over the past 30 days, the larger its fall over the next 10 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `058-02.g1.g1.g1_calm-uptrend-high-close-fades` (from F1, F2, F3): In a rising, calm market, the nearer a coin's daily close sits to the top of that day's high-low range, the larger its fall against its normal drift over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
