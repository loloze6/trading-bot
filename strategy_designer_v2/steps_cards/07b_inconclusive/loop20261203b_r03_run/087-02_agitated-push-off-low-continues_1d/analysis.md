---
line: 7.b inconclusive
backtest: 087-02_agitated-push-off-low-continues_1d
idea tested: 087-02_agitated-push-off-low-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5409 USD
---
## Findings
- **F1:** In rising agitated markets, moderate pushes off the 3-day closing low carry the further rise: on the 3-day non-overlapping grid, pushes of 1 to 2.5 swings are followed by +3.6 % above the coin's 3-day drift (t 2.56, 39 cases on 31 days), and pushes of 1 to 2 swings by +3.8 % (t 2.46, 32 cases); bars at or below 1 swing show +0.03 % (t 0.02, 120 cases).
- **F2:** The plan's 2-swing threshold cuts the effect in two: it drops the strongest band (1 to 2 swings) and keeps a part where the largest pushes give back. Above 2 swings the grid shows +1.4 % (t 0.50, 18 cases). Among step-5-like forecast cases, pushes of 2 to 2.5 swings give +3.3 % (t 1.82, 17 cases), 2.5 to 3 give +2.7 % (12 cases), and above 3 give −1.0 % (7 cases). This is why the larger-forecast half failed the test (−1.37 % against the smaller half) even though the overall mean is positive (+1.36 %, t 1.50, 153 cases).
- **F3:** Measured as the brief states it, the 3-day return in units of the 30-day swing, the further 3-day rise is graded at the top. The excess return is −0.5 % for a scaled 3-day return of 0 to 0.5, −0.4 % for 0.5 to 1, +4.0 % for 1 to 1.5 (t 1.66, 20 cases) and +9.1 % above 1.5 (t 1.72, 10 cases); Spearman 0.17 (p 0.10) on rising cases.
- **F4:** The same pattern holds over 5 days. A scaled 3-day return of 1 to 1.5 gives +5.3 % (t 2.90, 13 cases) and above 1.5 gives +7.1 % (7 cases), against −2.6 % for 3-day falls of 0 to −1 swing; pushes of 1 swing or more give +5.1 % (t 2.44, 21 cases).
- **F5:** The effect belongs to this regime. On the 3-day grid, pushes of 2 swings or more give +1.4 % in rising agitated markets but −4.4 % in choppy agitated, −0.8 % in rising calm and −2.8 % in falling calm markets.
- **F6:** The effect is uneven across coins and years in the explore half. On forecast cases ETH gives +2.8 % (t 2.01, 18 cases), XRP +3.2 % (8 cases) and XMR +0.6 % (13 cases); by year, 2021 gives +2.9 % (t 1.53, 29 cases) and 2020 gives −0.1 % (10 cases). The test's 153 cases on 113 days are too few for a mean of +1.36 % with this dispersion (a usual 3-day move of 8.25 %).

## Ideas
- `087-02.b1_scaled-three-day-rise-continues` (from F3, F4, F5): In a rising, agitated market, a coin whose 3-day return is large against its 30-day daily swing keeps rising over the next 3 days, and the larger that scaled 3-day rise, the larger the further rise.
- `087-02.b2_scaled-rise-continues-five-days` (from F4, F3, F5): In a rising, agitated market, a coin whose 3-day return is large against its 30-day daily swing keeps rising over the next 5 days, and the larger that scaled 3-day rise, the larger the further rise.
- `087-02.b3_push-off-low-more-coins` (from F6, F2): In a rising, agitated market, a coin whose close stands far above its lowest close of the last 3 days, measured in units of its 30-day daily swing, keeps rising over the next 3 days, and the farther above that low it stands, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
