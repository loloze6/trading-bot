---
backtest: 127-02_heavy-volume-less-stretch-rises_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7827 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3345 | above 0 | no |
| Lowest Sharpe, one window left out | 0.573 | above 0 | yes |
| Calmar | 0.4176 | above 0.75 | no |
| Trades per day | 0.2356 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.750 % |
| Yearly return | +22.5 % (over 7.44 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | 9.92 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 214 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-02_heavy-volume-less-stretch-rises_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
