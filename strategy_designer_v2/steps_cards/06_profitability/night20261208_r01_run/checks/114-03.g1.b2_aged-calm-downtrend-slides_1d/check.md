---
backtest: 114-03.g1.b2_aged-calm-downtrend-slides_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2972 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.481 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5946 | above 0 | no |
| Calmar | -0.267 | above 0.75 | no |
| Trades per day | 0.07556 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.701 % |
| Yearly return | -24.9 % (over 4.89 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -4.24 bps |
| Days of the regime | 24 % of the coins' days |
| Periods of the regime | 142 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.b2_aged-calm-downtrend-slides_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
