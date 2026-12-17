---
backtest: 133-01.b2_tested-low-more-coins_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4041 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.299 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4748 | above 0 | no |
| Calmar | -0.1259 | above 0.75 | no |
| Trades per day | 0.03453 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.985 % |
| Yearly return | -9.1 % (over 10.58 years) |
| Days in a position | 12 % of the days of the regime |
| Mean daily return, on days in a position | -17.73 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 241 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b2_tested-low-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
