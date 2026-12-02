# The candidates: agreement and stability (extra.py)

## v6: every boxed position, the two halves of the windows

| measure | w1-w16: wrong share | w1-w16: per 1,000, wrong / right | w17-w32: wrong share | w17-w32: per 1,000, wrong / right |
|---|---|---|---|---|
| 0. the rule's own verdict 19 days later | 22 % | +9.71 / +4.47 | 29 % | +1.79 / +0.20 |
| 1. hindsight, the rule on a centred window | 63 % | +7.28 / +2.68 | 48 % | +0.89 / +0.51 |
| 1b. hindsight, the move of the next 20 days | 41 % | +4.93 / +6.06 | 45 % | +0.79 / +0.55 |
| 2. distance to a change | 38 % | +6.76 / +4.89 | 50 % | +1.08 / +0.22 |
| 2b. the 20 days before a change only | 25 % | +8.72 / +4.55 | 32 % | +1.55 / +0.22 |
| 3. a faster rule | 29 % | +5.10 / +5.80 | 34 % | +0.71 / +0.62 |
| 3b. a slower rule | 12 % | +3.43 / +5.89 | 13 % | +0.60 / +0.66 |
| 4. the market's label | 23 % | +3.63 / +6.19 | 38 % | +0.76 / +0.58 |
| 4b. BTC's label | 24 % | +4.22 / +6.02 | 43 % | +0.80 / +0.54 |

## Agreement of the verdicts, coin-day by coin-day (share of the portfolio's coin-days where two measures give the same verdict, %)

| measure | confirmed | centred | move | edge | edge_before | fast | slow | market | btc |
|---|---|---|---|---|---|---|---|---|---|
| 0. the rule's own verdict 19 days later | 100 | 48 | 58 | 81 | 96 | 73 | 67 | 64 | 65 |
| 1. hindsight, the rule on a centred window | 48 | 100 | 41 | 45 | 47 | 57 | 47 | 52 | 49 |
| 1b. hindsight, the move of the next 20 days | 58 | 41 | 100 | 54 | 58 | 46 | 56 | 46 | 47 |
| 2. distance to a change | 81 | 45 | 54 | 100 | 84 | 65 | 67 | 65 | 66 |
| 2b. the 20 days before a change only | 96 | 47 | 58 | 84 | 100 | 73 | 65 | 65 | 65 |
| 3. a faster rule | 73 | 57 | 46 | 65 | 73 | 100 | 57 | 65 | 64 |
| 3b. a slower rule | 67 | 47 | 56 | 67 | 65 | 57 | 100 | 64 | 60 |
| 4. the market's label | 64 | 52 | 46 | 65 | 65 | 65 | 64 | 100 | 82 |
| 4b. BTC's label | 65 | 49 | 47 | 66 | 65 | 64 | 60 | 82 | 100 |

## one generation (no rule 3, shared days 0.6): every boxed position, the two halves of the windows

| measure | w1-w16: wrong share | w1-w16: per 1,000, wrong / right | w17-w32: wrong share | w17-w32: per 1,000, wrong / right |
|---|---|---|---|---|
| 0. the rule's own verdict 19 days later | 22 % | +5.39 / +3.08 | 30 % | +1.39 / +0.13 |
| 1. hindsight, the rule on a centred window | 64 % | +4.53 / +1.90 | 49 % | +0.56 / +0.49 |
| 1b. hindsight, the move of the next 20 days | 41 % | +3.37 / +3.74 | 46 % | +0.56 / +0.46 |
| 2. distance to a change | 38 % | +3.99 / +3.34 | 52 % | +0.85 / +0.14 |
| 2b. the 20 days before a change only | 26 % | +5.09 / +3.07 | 34 % | +1.25 / +0.13 |
| 3. a faster rule | 30 % | +2.87 / +3.90 | 35 % | +0.52 / +0.50 |
| 3b. a slower rule | 11 % | +2.79 / +3.69 | 13 % | +0.49 / +0.51 |
| 4. the market's label | 24 % | +2.61 / +3.89 | 39 % | +0.53 / +0.49 |
| 4b. BTC's label | 24 % | +2.13 / +4.05 | 44 % | +0.64 / +0.41 |
