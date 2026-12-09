---
line: 7.b inconclusive
backtest: 114-02.g1_rising-agitated-sharp-fall-rebound_1d
idea tested: 114-02.g1_rising-agitated-sharp-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4238 USD
---
## Findings
- **F1:** Inside rising agitated, the rebound grows with the fall. The next-day return above the coin's drift is -0.16 % (t -0.35, 143 cases) for the smallest quarter of falls and +1.30 % (t 2.71, 143 cases) for the largest quarter, with a Spearman correlation of fall against next-day excess of 0.128 over 571 cases. The effect is on the idea's side but only partly graded, which is why the overall +0.31 % (t 1.23) does not clear the bar.
- **F2:** The effect lasts one day only. In-regime falls are followed by +0.31 % (t 1.23, 571 cases) over 1 day, then +0.05 % (t 0.10, 305 cases) over 2 days, +0.06 % (t 0.08, 177 cases) over 3 days and -0.02 % (t -0.02, 138 cases) over 5 days.
- **F3:** The effect is mixed across coins and years. By coin it runs from +0.97 % (XMR, t 1.57) and +0.54 % (ETH, t 1.22) to -1.84 % (DOGE, t -1.36) and -0.18 % (ATOM, t -0.34). By year it is +0.72 % (t 2.09, 143 cases) in 2020 against +0.10 % (t 0.28, 348 cases) in 2021. Most of the dispersion comes from the coins' own large daily swings (5.19 % usual move), not from a negative sign.
- **F4:** The rebound lives almost entirely at the turn of the month, the brief's own situation. In-regime falls on calendar days 28 to 3 are followed by +1.56 % (t 3.06, 101 cases), against +0.05 % (t 0.16, 470 cases) on other days. Within the turn of the month, the larger half of falls gives +2.44 % (t 2.60, 39 cases) against +1.00 % (t 1.73, 62 cases) for the smaller half. The turn-of-month case is positive in every year (2017 +1.57 %, 2020 +1.48 % t 1.83, 2021 +1.66 % t 2.23) and on 5 of 6 coins.
- **F5:** The brief's turn-of-month lift shows on all days, not just falls. The next-day excess after days 28 to 31 is +0.53 % (t 2.93, 604 days), after days 28 to 3 it is +0.33 % (t 2.17, 1,168 days), and after days 15 to 21 it is -0.53 % (t -2.88). The brief's volume claim fails: log volume relative to the coin's same-weekday mean is 6 % lower at the turn of the month (t -3.51).
- **F6:** Per case, the tested idea's total move (+0.34 %) only equals the cost of a trade (0.34 %), so the book cannot pay on the average case. The strongest cases do clear it. The largest quarter of falls (+1.30 % excess, F1) is about 3.8 times the cost, and turn-of-month falls (+1.56 %, F4) are about 4.6 times the cost.
- **F7:** The test used 6 of the 19 available coins on 1d bars. The brief's BCH, ATOM, CRV, FIL, GRT and LDO are not in the data, while 13 coins with folds A to D data were not used (BTC, LTC, XRP, ZEC, LINK, UNI, AAVE, SOL, INJ, NEAR, SUI, TAO, ONDO). The result is on the predicted side (t 1.07), and more cases are available.

## Ideas
- `114-02.g1.b1_sharp-fall-rebound-more-coins` (from F1, F3, F7): In a rising, agitated market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.
- `114-02.g1.b2_turn-of-month-sharp-fall-rebound` (from F4, F2, F6): In a rising, agitated market, on the last day of a month and the first few days of the next, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
