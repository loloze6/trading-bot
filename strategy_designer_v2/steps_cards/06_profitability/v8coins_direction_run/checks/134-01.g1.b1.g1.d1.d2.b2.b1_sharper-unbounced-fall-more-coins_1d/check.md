---
backtest: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d
data: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA as XRPUSD, TRXUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, FILUSD, AVAXUSD, ALGOUSD, NEARUSD, LTCUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4397 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3901 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2141 | above 0 | yes |
| Calmar | 0.1347 | above 0.75 | no |
| Trades per day | 0.02471 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.422 % |
| Yearly return | +8.7 % (over 7.23 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | 16.46 bps |
| Days of the regime | 50 % of the coins' days |
| Periods of the regime | 195 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
