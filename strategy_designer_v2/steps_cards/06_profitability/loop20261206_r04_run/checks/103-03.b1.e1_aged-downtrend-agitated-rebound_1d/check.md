---
backtest: 103-03.b1.e1_aged-downtrend-agitated-rebound_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4534 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5761 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3005 | above 0 | yes |
| Calmar | 0.3415 | above 0.75 | no |
| Trades per day | 0.0558 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.044 % |
| Yearly return | +10.6 % (over 2.33 years) |
| Days in a position | 95 % of the days of the regime |
| Mean daily return, on days in a position | 5.11 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 72 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e1_aged-downtrend-agitated-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
