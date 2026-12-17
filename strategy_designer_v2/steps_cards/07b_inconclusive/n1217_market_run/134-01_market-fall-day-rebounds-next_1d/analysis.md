---
line: 7.b inconclusive
backtest: 134-01_market-fall-day-rebounds-next_1d
idea tested: 134-01_market-fall-day-rebounds-next
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5442 USD
---
## Findings
- **F1:** On the explore windows, the forecast-weighted mean excess next-day return is +0.85 % (t 2.09, 4054 cases on 980 days). The full test gives +0.27 % (t 1.51, 13793 cases). The effect is on the predicted side but short of the bar, and weaker on the windows not shown.
- **F2:** The effect lives in agitated markets. There the weighted mean excess is +1.29 % (t 2.44, 1086 cases, 479 days), against -0.06 % in calm markets (t -0.18, 1187 cases, 608 days). Calm cases dilute the pooled t.
- **F3:** Inside non-calm markets the grading shows at the top. The top third by forecast earns +1.89 % (t 2.62, 955 cases, 259 days), against +0.62 % (t 1.45) for the bottom third. Over all days, only the market's deepest decile gives a clear rebound: +1.64 % (t 2.08), with every other decile between -0.92 % and +0.42 %.
- **F4:** The rebound follows the market's fall, not the coin's own. In a day-clustered regression on cases, the market's scaled fall has beta -0.0049 (t -1.44) and the coin's own scaled fall has -0.00002 (t -0.01). Coins that fell less than the market rebound +0.40 % and those that fell more +0.52 %, which fits the brief's claim.
- **F5:** The effect is a one-day effect. On a non-overlapping 3-day grid the excess is 0.00 % (t 0.00, 1315 cases), and +0.32 % (t 0.25) in agitated markets.
- **F6:** The idea is too small to pay at its full width. Its total move per case is +0.21 % against a trade cost of 0.34 % (0.6 times), with an unusual move of +0.08 % (t 0.49, 1205 days). The book's Sharpe is 0.09, 0.70 below holding.
- **F7:** The agitated effect is positive in 9 of 12 explore windows and in all 7 coins with cases. The coins range from +0.31 % (ATOM) to +1.64 % (DOGE), with ADA at +1.55 % (t 2.78) and BCH at +1.60 % (t 2.60). It is not one coin or one period.

## Ideas
- `134-01.b1_agitated-market-fall-rebounds` (from F2, F3, F4, F5, F6, F7): After a day on which the crypto market as a whole falls, the coin rises over the next day, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days, only while the coin is in an agitated market.
- `134-01.b2_market-fall-rebound-wider-coins` (from F1, F4): After a day on which the crypto market as a whole falls, the coin rises over the next day, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
