---
backtest: 040-02.b1_calm-downtrend-falls-continue-all-coins_1d
data: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM as BTCUSD, ADAUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, XRPUSD, ALGOUSD, INJUSD, LTCUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1808 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1012 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.002183 | above 0 | yes |
| Calmar | -0.008156 | above 0.75 | no |
| Trades per day | 0.4194 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.087 % |
| Yearly return | -0.5 % (over 4.79 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | 2.85 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 141 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-02.b1_calm-downtrend-falls-continue-all-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
