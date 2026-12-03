---
backtest: 032-02.b1_calm-fall-depth-more-coins_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1067 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02697 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.1108 | above 0 | no |
| Calmar | -0.06729 | above 0.75 | no |
| Trades per day | 0.2906 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.363 % |
| Yearly return | -5.1 % (over 4.79 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 1.41 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/032-02.b1_calm-fall-depth-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
