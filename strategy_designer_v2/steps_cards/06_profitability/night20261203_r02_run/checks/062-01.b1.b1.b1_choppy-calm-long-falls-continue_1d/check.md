---
backtest: 062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d
data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4975 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5189 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.1723 | above 0 | yes |
| Calmar | 0.2101 | above 0.75 | no |
| Trades per day | 0.2021 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.024 % |
| Yearly return | +12.8 % (over 3.42 years) |
| Days in a position | 51 % of the days of the regime |
| Mean daily return, on days in a position | 10.30 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 114 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
