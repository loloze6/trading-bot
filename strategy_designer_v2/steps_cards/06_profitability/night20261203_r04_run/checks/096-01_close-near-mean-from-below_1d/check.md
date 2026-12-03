---
backtest: 096-01_close-near-mean-from-below_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2266 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.3063 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4694 | above 0 | no |
| Calmar | -0.1202 | above 0.75 | no |
| Trades per day | 0.02378 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.253 % |
| Yearly return | -8.0 % (over 4.79 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -1.51 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/096-01_close-near-mean-from-below_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
