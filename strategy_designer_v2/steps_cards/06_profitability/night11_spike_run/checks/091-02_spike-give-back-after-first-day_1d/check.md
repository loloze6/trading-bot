---
backtest: 091-02_spike-give-back-after-first-day_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4966 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.304 | above 0 | no |
| Mean daily return, on days in a position | -0.0007004 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.6415 | above 0 | no |
| Calmar | -0.1328 | above 0.75 | no |
| Trades per day | 0.1891 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.992 % |
| Yearly return | -10.6 % (over 10.58 years) |
| Days in a position | 37 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-02_spike-give-back-after-first-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
