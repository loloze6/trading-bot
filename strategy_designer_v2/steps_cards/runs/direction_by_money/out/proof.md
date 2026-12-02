# The direction by the money: proofs (b) and (c) (`proof.py`)

## v6 (11 strategies)

Weak windows: w18, w28, w30, w32. Contributions minus the portfolio's sum: 0.0e+00.

**The new rule: rising agitated, short** (need +14.79, supply +0.66, score +14.13); the old rule: falling calm, long. With every window: rising agitated, long; on the falling-market windows (w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31): falling calm, short.

| Rank | Box | Need: a full position there (points) | Supply: the portfolio took (points) | Score = need - supply, the money left |
|---|---|---|---|---|
| 1 | rising agitated, short | +14.79 | +0.66 | +14.13 |
| 2 | falling calm, short | +6.84 | +0.35 | +6.49 |
| 3 | rising calm, short | +5.88 | -0.01 | +5.89 |
| 4 | choppy calm, short | +5.14 | +0.59 | +4.55 |
| 5 | choppy agitated, short | +4.08 | +1.64 | +2.44 |
| 6 | falling agitated, short | +2.89 | +0.61 | +2.28 |
| 7 | falling agitated, long | -2.89 | +0.36 | -3.25 |
| 8 | choppy calm, long | -5.14 | -1.80 | -3.34 |
| 9 | choppy agitated, long | -4.08 | -0.19 | -3.89 |
| 10 | rising calm, long | -5.88 | -0.66 | -5.22 |
| 11 | falling calm, long | -6.84 | +0.95 | -7.79 |
| 12 | rising agitated, long | -14.79 | -3.54 | -11.25 |

- kinds, source of return: carry, value, volatility, flow and liquidity, relative value between assets, event (score +14.79); taken: trend +0.06; reversal +0.60; seasonality +0.21
- kinds, horizon: within a day, months (score +14.79); taken: days +0.66; weeks +0.01

## one generation (no rule 3, shared days 0.6) (19 strategies)

Weak windows: w12, w18, w21, w28, w30, w31, w32. Contributions minus the portfolio's sum: -2.2e-16.

**The new rule: falling calm, short** (need +39.60, supply +2.45, score +37.15); the old rule: falling calm, long (REGIME_OR_STRATEGY_PICTURE_RUN, Q1). With every window: rising agitated, long; on the falling-market windows (w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31): falling calm, short.

| Rank | Box | Need: a full position there (points) | Supply: the portfolio took (points) | Score = need - supply, the money left |
|---|---|---|---|---|
| 1 | falling calm, short | +39.60 | +2.45 | +37.15 |
| 2 | rising agitated, short | +22.35 | +0.39 | +21.96 |
| 3 | choppy calm, short | +15.50 | +1.37 | +14.13 |
| 4 | rising calm, short | +6.20 | +0.08 | +6.12 |
| 5 | choppy agitated, short | +5.09 | +0.59 | +4.50 |
| 6 | falling agitated, long | +1.03 | -0.37 | +1.40 |
| 7 | falling agitated, short | -1.03 | +0.05 | -1.08 |
| 8 | rising calm, long | -6.20 | -0.97 | -5.23 |
| 9 | choppy agitated, long | -5.09 | +0.37 | -5.46 |
| 10 | choppy calm, long | -15.50 | -1.75 | -13.75 |
| 11 | rising agitated, long | -22.35 | -1.56 | -20.79 |
| 12 | falling calm, long | -39.60 | -0.49 | -39.11 |

- kinds, source of return: carry, value, volatility, flow and liquidity, relative value between assets, event (score +39.60); taken: trend +1.99; reversal +0.46; seasonality +0.86
- kinds, horizon: months (score +39.60); taken: within a day +0.02; days +0.77; weeks +1.66

## v8 (15 strategies)

Weak windows: w12, w18, w21, w28, w30, w31. Contributions minus the portfolio's sum: 0.0e+00.

**The new rule: falling calm, short** (need +40.30, supply +2.66, score +37.64); the old rule: falling calm, long. With every window: rising agitated, long; on the falling-market windows (w7, w8, w9, w12, w17, w18, w19, w20, w21, w23, w26, w28, w30, w31): falling calm, short.

| Rank | Box | Need: a full position there (points) | Supply: the portfolio took (points) | Score = need - supply, the money left |
|---|---|---|---|---|
| 1 | falling calm, short | +40.30 | +2.66 | +37.64 |
| 2 | rising agitated, short | +19.32 | +0.43 | +18.89 |
| 3 | choppy calm, short | +15.91 | +1.60 | +14.31 |
| 4 | choppy agitated, short | +9.38 | +0.82 | +8.56 |
| 5 | rising calm, short | +6.85 | +0.37 | +6.48 |
| 6 | falling agitated, short | +0.94 | +0.50 | +0.44 |
| 7 | falling agitated, long | -0.94 | -0.31 | -0.63 |
| 8 | rising calm, long | -6.85 | -1.35 | -5.50 |
| 9 | choppy agitated, long | -9.38 | +0.10 | -9.48 |
| 10 | choppy calm, long | -15.91 | -1.90 | -14.01 |
| 11 | rising agitated, long | -19.32 | -1.63 | -17.69 |
| 12 | falling calm, long | -40.30 | -1.21 | -39.09 |

- kinds, source of return: carry, value, volatility, flow and liquidity, relative value between assets, event (score +40.30); taken: trend +2.26; reversal +0.39; seasonality +0.95
- kinds, horizon: months (score +40.30); taken: within a day +0.02; days +0.80; weeks +1.84
