---
backtest: 133-05.g1_funding-below-own-norm-rises_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1722 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4761 | above 0 | no |
| Lowest Sharpe, one window left out | 0.04606 | above 0 | yes |
| Calmar | 0.009518 | above 0.75 | no |
| Trades per day | 0.2478 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.643 % |
| Yearly return | +0.5 % (over 5.95 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | 2.10 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 192 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g1_funding-below-own-norm-rises_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
