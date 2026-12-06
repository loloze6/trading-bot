---
backtest: 040-02.g1_calm-downtrend-falls-persist_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1281 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.04845 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.06135 | above 0 | no |
| Calmar | -0.03632 | above 0.75 | no |
| Trades per day | 0.4152 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.054 % |
| Yearly return | -2.5 % (over 4.79 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | 2.01 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-02.g1_calm-downtrend-falls-persist_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
