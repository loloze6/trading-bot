---
backtest: 135-01_choppy-calm-swing-widening-falls_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6282 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.254 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7997 | above 0 | no |
| Calmar | -0.326 | above 0.75 | no |
| Trades per day | 0.176 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.000 % |
| Yearly return | -27.1 % (over 4.17 years) |
| Days in a position | 54 % of the days of the regime |
| Mean daily return, on days in a position | -12.12 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 145 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/135-01_choppy-calm-swing-widening-falls_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
