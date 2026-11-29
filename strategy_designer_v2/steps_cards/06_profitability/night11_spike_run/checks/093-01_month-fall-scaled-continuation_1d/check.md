---
backtest: 093-01_month-fall-scaled-continuation_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4546 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.262 | above 0 | no |
| Mean daily return, on days in a position | -0.0006419 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.5385 | above 0 | no |
| Calmar | -0.1861 | above 0.75 | no |
| Trades per day | 0.227 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.505 % |
| Yearly return | -16.2 % (over 10.58 years) |
| Days in a position | 56 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/093-01_month-fall-scaled-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
