---
line: 7.g patterns
backtest: 134-02_held-up-coin-market-rebound_1d
idea tested: 134-02_held-up-coin-market-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3913 USD
---
## Findings
- **F1:** Across all coins, the next-day excess return rises only in the deepest market-fall seventh of days. In the lowest septile of the market's daily move against its 30-day mean absolute move, it is +117 bps per case (t 1.88, 260 days, 1109 cases). The other six septiles range from -67 to +27 bps, all with |t| under 1.7, so the effect is concentrated in deep falls, not graded smoothly.
- **F2:** On days the market fell more than one usual daily move, the next-day excess return is positive on all 10 coins: ADA +119 bps (t 2.47), ATOM +183 (t 2.47), ZEC +85 (t 2.01), LTC +62 (t 1.73), and BCH, CRV, DOGE, DOT, FIL, TRX between +42 and +541 with t under 1.3. Coins share those days, so the 10 are not independent tests.
- **F3:** The rebound after a market fall beyond one usual move lives in agitated markets, not calm ones. It is +274 bps in choppy agitated (t 2.11, 55 days), +202 in falling agitated (t 1.91, 26 days) and +37 in rising agitated (t 0.58, 122 days). Against that, it is +66 in choppy calm (t 1.03), -18 in falling calm (t -0.32) and -5 in rising calm (t -0.06).
- **F4:** On days the market fell, the coin's own move against the market does not grade the next day. Across the five quintiles of coin-minus-market move, the excess return is +59, +38, +54, -17 and +55 bps (t 1.40, 1.20, 0.89, -0.63, 1.52). The tested filter (the coin held up) therefore adds nothing. It also drops most of the deep-fall days that carry F1, which fits the tested idea's -0.03 % unusual move (t -0.25).
- **F5:** The coin's own deep fall shows a rebound of the same order as the market's: +98 bps in its lowest own-move septile (t 1.77, 432 days). Without a joint split, round 1 cannot tell whether the market's fall or the coin's own fall carries the rebound.
- **F6:** In falling calm markets the next day is weak in general: -48 bps over all days (t -2.36, 574 days), and -103 bps after a market rise beyond one usual move (t -2.57, 108 days). It is one of about 60 cells examined, and the map already holds 8 falling-calm short strategies, including a calm downtrend relief fade. So it is not taken as a discovery.
- **F7:** The other angles show nothing that stands out:

## Ideas
- `134-02.g1_agitated-market-fall-rebound` (from F1, F2, F3, F4): In an agitated market, on a day the crypto market as a whole falls, a coin rises over the next day, and the rise is larger the deeper the market's one-day fall is against its usual daily swing over the past 30 days, whatever the coin's own move that day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
