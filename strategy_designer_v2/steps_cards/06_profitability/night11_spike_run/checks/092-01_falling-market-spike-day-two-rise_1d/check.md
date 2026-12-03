---
backtest: 092-01_falling-market-spike-day-two-rise_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.481 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3269 | above 0 | no |
| Mean daily return, on days in a position | 0.002774 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.2732 | above 0 | yes |
| Calmar | 0.3056 | above 0.75 | no |
| Trades per day | 0.008868 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.196 % |
| Yearly return | +1.7 % (over 10.58 years) |
| Days in a position | 2 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar; Trades per day
Record: `steps_cards/04_backtest/night11_spike_run/backtests/092-01_falling-market-spike-day-two-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
