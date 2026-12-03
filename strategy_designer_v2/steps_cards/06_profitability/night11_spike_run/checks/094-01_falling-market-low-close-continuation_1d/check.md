---
backtest: 094-01_falling-market-low-close-continuation_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.3718 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.18 | above 0 | no |
| Mean daily return, on days in a position | -0.0006451 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.5739 | above 0 | no |
| Calmar | -0.1485 | above 0.75 | no |
| Trades per day | 0.1991 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.300 % |
| Yearly return | -11.6 % (over 10.58 years) |
| Days in a position | 39 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/094-01_falling-market-low-close-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
