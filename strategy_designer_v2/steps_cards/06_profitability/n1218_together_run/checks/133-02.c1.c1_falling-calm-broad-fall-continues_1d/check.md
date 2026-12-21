---
backtest: 133-02.c1.c1_falling-calm-broad-fall-continues_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1715 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.4007 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3903 | above 0 | no |
| Calmar | -0.2184 | above 0.75 | no |
| Trades per day | 0.1987 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.475 % |
| Yearly return | -17.6 % (over 4.55 years) |
| Days in a position | 89 % of the days of the regime |
| Mean daily return, on days in a position | -2.48 bps |
| Days of the regime | 25 % of the coins' days |
| Periods of the regime | 129 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c1.c1_falling-calm-broad-fall-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
