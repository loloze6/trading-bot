---
line: 7.g patterns
backtest: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider_4h
idea tested: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4636 USD
---
## Findings
- **F1:** In a calm market, a 4-hour close below the lowest low of the previous 24 hours on heavy volume (at least 1.5 times the 30-bar mean) is followed by a 3-bar (12-hour) return below the coin's normal drift. The long excess is −0.95 % (t −3.64, 364 cases on 208 days, grid offset 0). It points the same way on the two other grid offsets: −0.81 % (t −2.38, 297 cases) and −1.01 % (t −2.28, 266 cases).
- **F2:** The same calm heavy down-break effect is larger in the later windows than the earlier ones. It is −1.59 % (t −3.96, 152 cases, 70 days) in w13–w18 against −0.49 % (t −1.52, 212 cases) in w1–w12. It is negative on 7 of the 9 coins with cases, for example BTC −0.67 % (t −2.42, 87 cases), LTC −0.94 % (t −2.44, 76 cases) and ZEC −1.29 % (t −2.66, 54 cases).
- **F3:** The calm heavy down-break effect is strongest in calm markets that are not falling, and weakest in the falling calm market where the map already holds 8 short books. It is −1.44 % in rising calm (t −3.69, 97 cases), −1.31 % in choppy calm (t −2.65, 95 cases) and −0.48 % in falling calm (t −1.43, 172 cases).
- **F4:** In agitated or unsettled markets, heavy down breaks show no lean, and light-volume down breaks show none either, so the calm effect needs the heavy volume. Heavy down breaks are +0.30 % in agitated (t 0.62, 315 cases) and −0.05 % in unknown (t −0.16, 363 cases). Light-volume down breaks are +0.10 % overall (t 0.53, 1314 cases).
- **F5:** Grading by depth inside calm heavy down breaks is only partial.
- **F6:** The brief's own situation, a bar that pierces the 24-hour extreme and closes back inside, shows no lean back into the range at 3 bars. After upper sweeps the long excess is −0.10 % (t −0.83, 2474 cases); after lower sweeps it is −0.05 % (t −0.37, 2218 cases). At 6 bars upper sweeps give −0.36 % (t −1.49). The reversal effect is not in these bars.
- **F7:** The tested heavy up-break continuation grades by depth. On the 12:00 UTC bars, the depth terciles give +0.13 % (t 0.49), +1.48 % (t 3.84) and +2.71 % (t 1.96). In the all-bars depth × volume terciles, the deepest and heaviest cell gives +3.0 % against −0.18 % in the shallowest and lightest cell. Its strongest regime is rising agitated, at +1.19 % (t 3.57, 219 cases). That cell is already held by 10 long books, so it is not a discovery.

## Ideas
- `133-01.c1.g1.b1.b1.g1_calm-heavy-breakdown-continues` (from F1, F2, F3, F4, F5): In a calm market, when a 4-hour bar closes below the lowest low of the coin's previous 24 hours on volume heavy against its previous five days, the price keeps falling over the next 12 hours. The fall is larger the farther below that low the bar closed, measured in the coin's usual bar range of the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
