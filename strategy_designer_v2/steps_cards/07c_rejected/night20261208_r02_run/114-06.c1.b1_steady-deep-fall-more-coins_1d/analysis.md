---
line: 7.c no effect
backtest: 114-06.c1.b1_steady-deep-fall-more-coins_1d
idea tested: 114-06.c1.b1_steady-deep-fall-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4339 USD
---
## Findings
- **F1:** The tested idea shows no effect. The main measure is -0.0196 with a t of -0.77 over 102 independent case-days. Its size points the other way: the unusual move per case is +1.60 % (t 0.99, 453 days), 0.024 of a usual move. The book lost money: Sharpe -1.08, -36.9 % a year.
- **F2:** Across all 28-day falls, a deeper fall did not lead to a further fall; if anything it led to a small bounce. Depth against the next 28-day excess return has a Spearman of +0.08, and +0.13 at 14 days. The deepest quintile (mean -35 %) shows only -3.6 % excess (t -0.62), against -11.4 % (t -2.37) for the -15 % quintile.
- **F3:** On all falls, a smooth fall did not continue more than a jumpy one. At 28 days the smooth half shows -3.7 % (t -0.59, 78 cases) and the jumpy half -6.0 % (t -1.23, 77 cases), and the plan's supporting check came out +0.0083, failed.
- **F4:** The continuation the idea describes exists only in calm markets. Calm 28-day falls are followed by -12.3 % excess over 28 days (t -2.02, 46 cases, 19 days), against -1.3 % (t -0.18) in agitated markets. On the plan's grid in calm, falls show -14.0 % (t -2.30).
- **F5:** Inside calm falls, smoothness grades the continuation the brief's way. The smooth half shows -18.2 % (t -2.77) and the jumpy half -9.8 % (t -1.23), 23 cases each over 12 days. Smoothness against excess return has a Spearman of -0.13.
- **F6:** Inside calm falls, depth does not grade the continuation the idea's way. The shallowest volatility-scaled third shows -22.2 % (t -4.58), the deepest -9.8 % (t -2.07), and depth against excess return has a Spearman of -0.27.
- **F7:** The calm continuation of falls holds across coins and years. By coin: LTC -16.1 % (t -2.71), XMR -22.4 % (t -2.98), XRP -9.0 % (t -1.82), ZEC -10.6 %, BTC -7.9 %. By year: 2016 -6.7 % (t -2.70), 2018 -20.8 % (t -1.86), 2019 -11.2 % (t -3.36). Calm rises also lagged (-9.6 %, t -1.36), so part of the calm weakness is not specific to falls.
- **F8:** In agitated markets a deeper 28-day fall is followed by a better next 28 days, the opposite of the idea. Depth against excess return has a Spearman of +0.29 at 28 days (47 cases) and +0.28 at 14 days (87 cases), while agitated rises go on to +13.3 % (t 1.72).

## Ideas
- `114-06.c1.b1.c1_calm-steady-slide-continues` (from F4, F5, F7): In a calm market, the more of a coin's 28-day fall came in many small down days rather than a few large drops, the further the coin keeps falling over the next 28 days.
- `114-06.c1.b1.c2_agitated-deep-fall-rebounds` (from F2, F4, F8): In an agitated market, the deeper a coin's 28-day fall, the more the coin rises over the next 28 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
