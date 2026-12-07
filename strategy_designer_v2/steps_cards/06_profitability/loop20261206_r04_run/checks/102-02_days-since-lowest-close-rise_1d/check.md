---
backtest: 102-02_days-since-lowest-close-rise_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3987 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1524 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2038 | above 0 | yes |
| Calmar | 0.2761 | above 0.75 | no |
| Trades per day | 0.02415 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.916 % |
| Yearly return | +5.6 % (over 2.51 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 1.91 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/102-02_days-since-lowest-close-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
