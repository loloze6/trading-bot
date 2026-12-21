---
backtest: 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9483 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.002309 | above 0 | no |
| Lowest Sharpe, one window left out | 0.8263 | above 0 | yes |
| Calmar | 1.229 | above 0.75 | yes |
| Trades per day | 0.18 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.162 % |
| Yearly return | +38.0 % (over 6.18 years) |
| Days in a position | 60 % of the days of the regime |
| Mean daily return, on days in a position | 17.94 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 157 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
