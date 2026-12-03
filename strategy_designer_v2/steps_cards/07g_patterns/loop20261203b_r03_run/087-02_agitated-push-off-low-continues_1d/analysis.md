---
line: 7.g patterns
backtest: 087-02_agitated-push-off-low-continues_1d
idea tested: 087-02_agitated-push-off-low-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5201 USD
---
## Findings
- **F1:** In rising agitated bars (3-day grid, 170 cases on 84 days, ETH, XMR and XRP), the day's high-to-low range measured in units of the 30-day daily swing is the only one of ten features tested that clearly grades the next 3 days' return over the coin's normal drift. Its Spearman rho is 0.264 (p 0.0005). The widest quartile earns +4.64 % and the narrowest −1.41 % (Welch t 2.44). The linear slope is 0.032 per swing unit, with t 2.99.
- **F2:** The tested push off the 3-day low does not grade the move. Its rho is −0.010 (p 0.89), with the same 170 cases, which matches step 5's failed supporting check (larger half minus smaller half −1.38 %). The 5-day and 10-day scaled returns, the 1-day return, the close location in the day and the volume ratio show no grading either (|rho| ≤ 0.04).
- **F3:** The wide-range effect holds in every split we looked at:
- **F4:** The effect is less steady across grid offsets for a single day's range: rho is 0.264, 0.182 and −0.009 at offsets 0, 1 and 2. The 3-day range (the 3-day high minus the 3-day low, in 30-day swings) is positive at every offset: rho 0.163, 0.173 and 0.107, top-minus-bottom quartile about +3.6 to +5.6 %, p 0.03, 0.03 and 0.16.
- **F5:** The forward 1-day return is concentrated in the wider days, using all rising agitated days in range quintiles. It is +1.59 % and +1.22 % in the top two quintiles, against −0.12 %, +0.16 % and −0.03 % in the lower three (about 103 days each).
- **F6:** The tested book holds a position on only 8 % of the narrow-range cases but 29 % of the wide-range ones. So part of its gain (Sharpe 0.72, yearly +15.5 %) likely comes from wide days rather than from the push. On these days the unusual move per case (wide half about +4 % over 3 days) is more than ten times the 0.32 % cost of a trade.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `087-02.g1_agitated-rise-wide-day-continuation` (from F1, F2, F3, F5, F6): In a rising, agitated market, a coin whose last day spanned a wide high-to-low range, measured in units of its 30-day daily swing, rises more than usual over the next 3 days, whichever way that day closed. The wider the range, the larger the rise.
- `087-02.g2_agitated-rise-three-day-range-continuation` (from F1, F3, F4): In a rising, agitated market, the wider a coin's 3-day high-to-low range in units of its 30-day daily swing, the more the coin rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
