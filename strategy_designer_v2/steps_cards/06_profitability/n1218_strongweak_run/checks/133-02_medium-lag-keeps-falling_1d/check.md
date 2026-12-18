---
backtest: 133-02_medium-lag-keeps-falling_1d
data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.7633 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.684 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8704 | above 0 | no |
| Calmar | -0.2881 | above 0.75 | no |
| Trades per day | 0.1628 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.846 % |
| Yearly return | -28.3 % (over 10.58 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | -9.29 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-02_medium-lag-keeps-falling_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
