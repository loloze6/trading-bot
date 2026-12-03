---
backtest: 040-01.b1_calm-downtrend-falls-more-coins_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1647 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.08506 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.01769 | above 0 | no |
| Calmar | -0.01982 | above 0.75 | no |
| Trades per day | 0.4196 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.123 % |
| Yearly return | -1.3 % (over 4.79 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | 2.64 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-01.b1_calm-downtrend-falls-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
