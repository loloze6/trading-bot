---
line: 7.e profitable but not proven
backtest: 107-03.e1.e3_very-smooth-climbers-lead_1d
idea tested: 107-03.e1.e3_very-smooth-climbers-lead
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6123 USD
---
## Findings
- **F1:** Inside rising calm, the book earned 51.0 bps a day over 842 days (t 4.18), close to holding the same coin-days (54.5 bps). Of that, 19.8 bps came from the market's own rise and 31.2 bps from timing (t 2.58), so about 40 % of the gain is the coins' drift and not the idea.
- **F2:** Two coins carry the gain: BTC added 2.65 and ETH 2.53 of a 4.29 total of summed daily gains, while ALGO, BCH, DOGE and LTC were each negative. The 10 best days alone add 1.92, and 2020 (2.84) plus 2017 (1.37) hold most of it. Windows w14 and w15 add 2.95.
- **F3:** The tested forecast (standardised against its own 60 days, then squared) is a weak ranker. Its Spearman correlation with the 5-day forward return among positive-forecast grid cases is only 0.10 (198 cases), and step 5 measured the size of the unusual move at +0.00 % (t 0.00, 286 cases).
- **F4:** What the book does capture is the on/off line between a positive and a zero forecast. On the 5-day grid, positive-forecast cases beat the coin's mean 5-day return by +2.06 % (198 cases, 130 days), while zero-forecast cases fall short of it by -2.31 % (79 cases). The Welch t of the difference is 3.04, but the positive cases alone have t 1.62 against holding.
- **F5:** The raw smoothness ratio does add to the size of the rise. Measured as the 20-day log return over the 20-day daily standard deviation times √20, its standardised 5-day slope is +3.83 % per standard deviation (t 2.54 clustered by day, 149 cases). With the 20-day return in the same regression it stays at +4.76 % (t 2.61), while the 20-day return turns to -1.17 % (t -0.53). So steadiness, not distance, carries it.
- **F6:** Within the top tercile of 20-day return, the smoothest tercile is followed by +8.95 % excess over 5 days against +3.44 % for the least smooth. The plain share of up days adds nothing once the 20-day return is held (t 0.44), so the brief's up-day count is a weaker footprint than the swing-scaled ratio.
- **F7:** At 10 days, the smoothness ratio's slope is +7.77 % per standard deviation alone (t 2.67, 74 cases), and the rank correlation of the forecast rises from 0.10 at 5 days to 0.19 at 10 and 0.27 at 20. The effect may build over longer than the plan's 5-day horizon.
- **F8:** Nearness to the 60-day high is the strongest single predictor in rising calm: +3.47 % per standard deviation over 5 days (t 3.48), +7.10 % over 10 days (t 3.60), and t 2.96 with the 20-day return held. The map already holds this idea in rising calm long (107-01.e1.e1, 110-03.e2.e1), so it is not a discovery.

## Ideas
- `107-03.e1.e3.e1_swing-counted-calm-climb` (from F3, F5, F6): In a rising, calm market, the larger a coin's 20-day rise counted in its own usual 20-day swings (the 20-day return over the daily return swing scaled to 20 days), the more the coin rises over the next 5 days, at the same size of 20-day return.
- `107-03.e1.e3.e2_smooth-climb-ten-day` (from F5, F7): In a rising, calm market, the larger a coin's 20-day rise counted in its usual 20-day swings, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
