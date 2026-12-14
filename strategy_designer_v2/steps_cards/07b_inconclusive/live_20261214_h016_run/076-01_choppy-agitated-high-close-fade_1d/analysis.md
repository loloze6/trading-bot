---
line: 7.b inconclusive
backtest: 076-01_choppy-agitated-high-close-fade_1d
idea tested: 076-01_choppy-agitated-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3875 USD
---
## Findings
- **F1:** The verdict's main measure is on the side the idea predicts but short of the bar: the |forecast|-weighted next-day short excess gain is +0.34 % with t 1.28 over 881 cases on 606 days, and the supporting check passes (top third minus bottom third +1.02 %). On the explore half alone the same measure is +0.41 % with t 0.91 (328 cases, 244 days).
- **F2:** The effect is too thin for this data because the test reached few of the brief's coins. All 881 cases come from a handful of coins, and in the explore half they come from only six: LTC 106, ZEC 105, BTC 53, ETH 50, ATOM 8, DOGE 6. The record ran LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ and CRV, which leaves out XMR, XRP, ADA, LINK, TRX, UNI, SOL, NEAR, SUI, TAO and ONDO, eleven of the brief's 19 coins. The regime also covers only 6 % of the coins' days.
- **F3:** The effect sits in the closes nearest the high and is absent below them. In the regime, the unweighted short excess gain by close location is:
- **F4:** Coin and year swings drown the effect. Among closes above the middle, the per-coin means run from −2.9 % (DOGE, 6 cases) through −0.39 % (LTC, 106) to +0.40 % (ZEC, 105), and the yearly means from −1.57 % (2017) to +1.14 % (2019), all with |t| below 1.6.
- **F5:** The fade does not reach past the next day. On non-overlapping grids, the short excess for closes above the middle is +0.00 % at 1 day, −0.58 % at 2 days (t −0.63), −0.92 % at 3 days (t −0.80) and +0.44 % at 5 days (t 0.21). The plan's one-day horizon is the right one.
- **F6:** The fade of high closes is not specific to choppy agitated markets. For closes in the top fifth of the range:
- **F7:** The mirror side holds clearly. In the regime, closes in the bottom fifth of the range are followed by strength: the short excess is −1.52 % with t −2.67 over 90 cases. That is the long side of the brief, outside this research's short box.
- **F8:** The move barely covers what a trade costs. Per case, the total move is +0.31 %, which is 1.0 times the 0.31 % cost of a trade, and the unusual move is +0.46 % (t 1.87, 390 days), 1.5 times the cost. The book lost money: Sharpe −0.81, yearly return −27.8 %. A clear answer on the idea needs more cases, and a book that pays needs the strongest closes.

## Ideas
- `076-01.b1_high-close-fade-all-coins` (from F1, F2, F3, F8): In a choppy, agitated market, a coin that closes near the top of its day's high-low range falls over the next day, and the closer the close sits to the day's high, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
