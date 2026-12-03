---
backtest: 059-01.b2.b1_falling-calm-decline-more-coins_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.04592 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.1256 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2218 | above 0 | no |
| Calmar | -0.1453 | above 0.75 | no |
| Trades per day | 0.343 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.155 % |
| Yearly return | -9.8 % (over 4.79 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | -0.76 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/059-01.b2.b1_falling-calm-decline-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
