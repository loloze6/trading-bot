---
backtest: 103-03_wide-down-day-rebound_1d
data: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH as XRPUSD, TRXUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, CRVUSD, ADAUSD, AAVEUSD, FILUSD, ATOMUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.07145 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.0009943 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2231 | above 0 | no |
| Calmar | -0.08689 | above 0.75 | no |
| Trades per day | 0.1923 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.930 % |
| Yearly return | -4.2 % (over 2.97 years) |
| Days in a position | 53 % of the days of the regime |
| Mean daily return, on days in a position | 1.37 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 75 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-03_wide-down-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
