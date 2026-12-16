---
line: 7.b inconclusive
backtest: 133-02.e2_volume-lean-three-day-drift_1d
idea tested: 133-02.e2_volume-lean-three-day-drift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3750 USD
---
## Findings
- **F1:** The tested result is on the predicted side but just short of the bar. Step 5's main slope is +0.00080 per forecast unit with t 1.88 on 1037 rising-calm grid coin-days, 556 of them with a forecast above 0. On the explore half (414 grid coin-days), the 3-day unusual return rises across the forecast>0 terciles: +0.89 %, +1.45 %, +3.36 % (about 65 cases each). It is +1.90 % with a forecast above 0 against −0.35 % at 0 (Welch t 2.35).
- **F2:** The raw volume lean grades the 3-day unusual return in order across its quintiles: −0.67 %, −0.55 %, +0.82 %, +1.50 %, +1.60 % (67–68 cases each). The same quintiles give a 10-day spread from −1.83 % to +7.25 %. So the effect runs the way the brief says on both sides of the lean.
- **F3:** The effect is not explained by the coin's recent path. With the 20-day return and the up-day count as controls, the raw lean keeps t 2.29 at 3 days (337 cases) while the controls carry t 1.09 and 0.26. The clipped forecast's t is 1.90 at 3 days and 2.31 at 5 days. The forecast correlates only 0.28 with the 20-day return and 0.04 with the up-day count.
- **F4:** The evidence is thin per coin, which is why the test falls short. ETH carries the clearest slope (t 3.03, 144 cases). BTC is positive but weak (t 1.21, 150 cases). BCH, XRP and ZEC have only 29–42 cases each (t −0.22 to 0.48), and ATOM and DOGE have 6–9. By year, only 2020 reaches t 2.19 (137 cases); 2016 is flat (t −0.11, 61 cases).
- **F5:** The size is real and well above cost: the unusual move is +1.58 % per case (t 2.73 over 318 days, strength 0.186) against a 0.32 % trade cost, and the book earns a Sharpe of 2.01. A clear verdict needs more rising-calm coin-days, not a different effect.
- **F6:** The slope grows with the horizon on the explore half: t 1.86, 2.84, 3.45 and 3.43 at 1, 3, 5 and 10 days (414, 414, 409 and 384 cases). The plan's 3-day horizon reads the effect, just more weakly than the longer ones.

## Ideas
- `133-02.e2.b1_volume-lean-more-coins` (from F1, F3, F4, F5): In a rising calm market, the heavier a coin's average volume on its up days is than its average volume on its down days over the last 20 days, the more its price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
