---
backtest: 133-02_broad-rise-coin-pulls-back_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.045 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.926 | above 0 | no |
| Lowest Sharpe, one window left out | -1.148 | above 0 | no |
| Calmar | -0.3368 | above 0.75 | no |
| Trades per day | 0.2758 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.736 % |
| Yearly return | -33.3 % (over 10.58 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | -12.55 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 222 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02_broad-rise-coin-pulls-back_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
