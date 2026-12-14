---
backtest: 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.777 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6598 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.531 | above 0 | yes |
| Calmar | 2.981 | above 0.75 | yes |
| Trades per day | 0.3622 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.667 % |
| Yearly return | +67.5 % (over 7.44 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 23.32 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 214 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
