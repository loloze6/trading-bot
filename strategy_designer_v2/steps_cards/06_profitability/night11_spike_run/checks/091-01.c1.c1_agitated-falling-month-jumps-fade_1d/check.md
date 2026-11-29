---
backtest: 091-01.c1.c1_agitated-falling-month-jumps-fade_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.133 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6334 | above 0 | no |
| Mean daily return, on days in a position | 0.0002149 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | 0.04272 | above 0 | yes |
| Calmar | 0.0328 | above 0.75 | no |
| Trades per day | 0.09197 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.632 % |
| Yearly return | +0.9 % (over 10.58 years) |
| Days in a position | 20 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c1.c1_agitated-falling-month-jumps-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
