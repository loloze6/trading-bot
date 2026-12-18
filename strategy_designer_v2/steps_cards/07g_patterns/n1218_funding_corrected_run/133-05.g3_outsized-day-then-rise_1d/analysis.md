---
line: 7.g patterns
backtest: 133-05.g3_outsized-day-then-rise_1d
idea tested: 133-05.g3_outsized-day-then-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5977 USD
---
## Findings
- **F1:** The tested idea earns nothing beyond the coin's drift. Its unusual move per case is -0.18 % (t -0.61, 1965 days, 5229 cases), and its total move of +0.62 % is the drift of +0.79 %. Sorted by the signed day move, the grid shows no graded rise after outsized days: days below -2 usual moves average +0.04 % excess over 5 days (27 cases), days from -2 to -1 average -0.19 % (183), and only days above +2 reach +13.5 % (t 1.52, 45 cases).
- **F2:** In calm markets, the day's move carries on in its own direction, and more so the larger it was. On 459 calm grid cases, the 5-day excess return taken in the day's direction rises across terciles of the day's absolute move in 20-day standard deviations: -0.25 %, +0.70 %, +3.25 % (top minus bottom Welch t 2.88). Its mean is +1.23 % with t 2.08 when cases of one day are taken together (188 days).
- **F3:** The same carry-on shows on the signed move in calm markets: signed-move terciles give -4.08 %, -2.17 % and -0.80 % excess (top minus bottom t 2.85, 153 cases each). The Spearman correlation of the signed move with the 5-day excess is 0.134 in calm markets (p 0.004, 459 cases) against 0.024 in agitated ones (p 0.61, 468 cases). Within calm, it holds in rising calm (0.210, p 0.025, 114 cases) and falling calm (0.151, p 0.024, 224 cases), but not in choppy calm (-0.008, 121 cases).
- **F4:** The calm relation is not steady across windows. The correlation of the signed move with the 5-day excess in calm markets is positive in 7 of 11 windows, ranging from -0.528 to +0.511, with 19 to 119 cases each. The agitated relation changes sign from window to window, from -0.394 to +0.098.
- **F5:** Calm markets lag the coin's average whatever the day's move. Falling calm grid cases average -3.10 % excess over 5 days (t -4.42, 224 cases) and choppy calm -1.99 % (t -2.50, 121 cases). Falling calm short is already held by 8 strategies on the map.
- **F6:** The weekday effects do not stand out against seven weekdays tested. Next-day excess is +0.38 % on Fridays (t 2.35, 1339 days) and -0.34 % on Mondays (t -1.98, 1344 days). The 5-day grid shows Wednesday at -3.27 % (t -3.74) and Saturday at -3.12 % (t -3.26) but Sunday at +3.87 %, an alternation that points to grid alignment rather than a calendar effect.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-05.g3.g1_calm-outsized-day-continues` (from F2, F3, F4): In a calm market, the larger a coin's last daily move compared with its daily moves over the last 20 days, the further the coin keeps moving in that day's direction over the next 5 days: after a rise it rises, after a fall it falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
