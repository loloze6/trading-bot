---
backtest: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.04147 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.7435 | above 0 | no |
| Mean daily return, on days in a position | 4.909e-05 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.1596 | above 0 | no |
| Calmar | -0.00532 | above 0.75 | no |
| Trades per day | 0.09795 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.599 % |
| Yearly return | -0.2 % (over 9.92 years) |
| Days in a position | 26 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
