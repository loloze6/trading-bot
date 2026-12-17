---
line: 7.b inconclusive
backtest: 133-01_coin-ahead-of-the-market-keeps-its-lead_1d
idea tested: 133-01_coin-ahead-of-the-market-keeps-its-lead
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5011 USD
---
## Findings
- **F1:** Over the four folds the test's main measure is on the side the idea predicts but short of the bar: slope t +1.20 on 617 days (3,419 cases), supporting mean +0.107 %, and a size of +0.42 % per case over 5 days (t 1.95 on 1,574 days, strength 0.033), so the effect is too small for this data to show clearly.
- **F2:** In folds B and C the same 5-day slope is about zero (t -0.32, 1,710 cases on 305 days, sign-mean -0.04 %), and no year carries it (2018 t -1.56, 2019 -0.36, 2020 +0.90, 2021 -0.53); the positive t of the full test therefore comes from folds A and D, the folds where the market is counted over many more coins.
- **F3:** With only six coins the evidence splits by coin: BTC t +1.30 and ETH +1.75 lean the predicted way, XRP is +0.04, and LTC -0.46, XMR -1.16 and ZEC -1.84 lean the other way; each coin has only 285 cases.
- **F4:** No other horizon shows the effect in folds B and C: 1 day t +0.91, 10 days -0.82, 20 days -0.89, 40 days -1.47; a raw 60-day lead on the next 5 days gives t -1.19, and the raw 20-day lead gives t +0.01.
- **F5:** No regime holds it: by trend, rising t +0.34, falling -0.50, choppy -0.94; by agitation, agitated +0.92, calm -0.47, unknown -1.41, none near 2.
- **F6:** The grading is not monotonic in folds B and C: the next demeaned 5-day relative move by forecast quintile, lowest to highest, is -0.18 %, +0.39 %, -0.43 %, +0.38 %, -0.18 %, so there is no part of the forecast range where the effect concentrates.
- **F7:** The measured move is not too small to trade: the total move of +0.41 % per case is 2.1 times the 0.19 % cost of a trade, so what is missing is certainty, not size.

## Ideas
- `133-01.b1_lead-persists-wider-coin-set` (from F1, F2, F3, F7): When a coin has risen more than the market (the average daily move of the other large coins) over the last 20 days, it keeps rising more than the market over the next 5 days, and a coin that has lagged the market keeps lagging. The larger the coin's lead over the market, the larger its further lead.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
