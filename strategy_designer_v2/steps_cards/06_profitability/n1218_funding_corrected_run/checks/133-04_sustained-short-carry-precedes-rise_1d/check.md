---
backtest: 133-04_sustained-short-carry-precedes-rise_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4339 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.9552 | above 0 | no |
| Lowest Sharpe, one window left out | -0.572 | above 0 | no |
| Calmar | -0.1516 | above 0.75 | no |
| Trades per day | 0.1387 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.622 % |
| Yearly return | -5.7 % (over 5.95 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | -1.48 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 190 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-04_sustained-short-carry-precedes-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
