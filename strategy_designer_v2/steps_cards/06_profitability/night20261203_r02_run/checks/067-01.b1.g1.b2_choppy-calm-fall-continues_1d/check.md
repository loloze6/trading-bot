---
backtest: 067-01.b1.g1.b2_choppy-calm-fall-continues_1d
data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1375 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.159 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.2239 | above 0 | no |
| Calmar | -0.026 | above 0.75 | no |
| Trades per day | 0.1855 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.013 % |
| Yearly return | -1.8 % (over 3.42 years) |
| Days in a position | 49 % of the days of the regime |
| Mean daily return, on days in a position | 2.93 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 114 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/067-01.b1.g1.b2_choppy-calm-fall-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
