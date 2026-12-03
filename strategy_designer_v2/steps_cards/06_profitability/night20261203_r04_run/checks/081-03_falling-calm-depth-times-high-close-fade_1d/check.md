---
backtest: 081-03_falling-calm-depth-times-high-close-fade_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4916 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.5713 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8064 | above 0 | no |
| Calmar | -0.2672 | above 0.75 | no |
| Trades per day | 0.2815 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.774 % |
| Yearly return | -20.1 % (over 4.79 years) |
| Days in a position | 58 % of the days of the regime |
| Mean daily return, on days in a position | -7.88 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/081-03_falling-calm-depth-times-high-close-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
