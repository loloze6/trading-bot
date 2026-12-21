---
backtest: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.06614 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.2235 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2174 | above 0 | no |
| Calmar | -0.1003 | above 0.75 | no |
| Trades per day | 0.2228 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.750 % |
| Yearly return | -7.5 % (over 7.16 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | -0.89 bps |
| Days of the regime | 49 % of the coins' days |
| Periods of the regime | 195 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
