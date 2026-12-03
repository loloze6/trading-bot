---
backtest: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.04591 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.03378 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1823 | above 0 | no |
| Calmar | -0.0912 | above 0.75 | no |
| Trades per day | 0.2582 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.264 % |
| Yearly return | -7.0 % (over 4.79 years) |
| Days in a position | 84 % of the days of the regime |
| Mean daily return, on days in a position | 0.65 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
