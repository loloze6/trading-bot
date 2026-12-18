---
backtest: 133-05_negative-funding-precedes-rise_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.32 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4351 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1825 | above 0 | yes |
| Calmar | 0.1244 | above 0.75 | no |
| Trades per day | 0.1361 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.181 % |
| Yearly return | +4.8 % (over 6.29 years) |
| Days in a position | 37 % of the days of the regime |
| Mean daily return, on days in a position | 5.33 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 199 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05_negative-funding-precedes-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
