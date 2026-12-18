---
backtest: 133-03_sustained-long-carry-precedes-decline_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.05921 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.7004 | above 0 | no |
| Lowest Sharpe, one window left out | -0.08625 | above 0 | no |
| Calmar | -0.009026 | above 0.75 | no |
| Trades per day | 0.1382 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.803 % |
| Yearly return | -0.3 % (over 6.29 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 0.26 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 195 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-03_sustained-long-carry-precedes-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
