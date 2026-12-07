---
line: 7.b inconclusive
backtest: 107-01.e2_unusual-up-close-share_1d
idea tested: 107-01.e2_unusual-up-close-share
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.7642 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: slope 0.0033, t +1.52 over 299 cases on 133 dates, with the supporting check passed (mean excess +2.0 % on cases with forecast > 0); in the explore half the same slope is positive at 5 days (t 1.60, 277 cases, 164 dates) and at 10 days (t 1.18, 139 cases, 81 dates).
- **F2:** The effect is mixed across coins and years: the 10-day slope is positive on BTC (t 0.57), ETH (1.26), LTC (0.66), XRP (1.72) and ZEC (1.39), negative on BCH (t -1.35), and too thin to read on ALGO (4 cases) and DOGE (2 cases); by year it runs from t -0.21 to +0.81 with 4 to 43 cases a year.
- **F3:** The forecast's gain sits in its largest values: the top quintile of the 20-minus-60-day share earns +16.6 % excess over 10 days against -2.8 % to +0.6 % in the other four quintiles; cases with forecast > 0 earn +2.8 % excess against -4.0 % at forecast 0.
- **F4:** Most of the signal is the size of the past rise rather than steadiness. With the 20-day return beside it, the 20-day up share has t 0.42 against the return's 1.46 (67 dates), the forecast has t 0.26 against 1.60, and at case level the share difference has t 0.26 against 1.99. This leaves the brief's third test (steadiness beyond the trend) unanswered on this sample.
- **F5:** Rise per unit of daily swing over 20 days predicts the next move more clearly than the up share: t 2.43 at 10 days and t 2.66 at 5 days. Its excess runs from -5.1 % in the lowest quartile to +7.6 % in the highest, and it keeps t 2.07 without XRP. Beside the 20-day return it falls to t 1.03.
- **F6:** The size is too small for this sample to show. The unusual move per case is -0.13 % (t -0.09, 163 days) against a usual 10-day move of 16.91 %, while the total move of +1.58 % is 5.0 times the 0.32 % trade cost. The regime covers only 11 % of the coins' days, and only 8 coins ran in the explore half, so the cases are few. Ten coins with rising calm history in the data were not tested: XMR, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ and NEAR.

## Ideas
- `107-01.e2.b1_unusual-up-share-all-coins` (from F1, F2, F6): In a rising, calm market, the higher a coin's share of up closes over the last 20 days compared with its usual share over the last 60 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
