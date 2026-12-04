---
backtest: 107-03_shadow-trend-resumption-ten-days_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4454 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.01291 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.1346 | above 0 | yes |
| Calmar | 0.1617 | above 0.75 | no |
| Trades per day | 0.1563 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.317 % |
| Yearly return | +8.7 % (over 4.01 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 7.85 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-03_shadow-trend-resumption-ten-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
