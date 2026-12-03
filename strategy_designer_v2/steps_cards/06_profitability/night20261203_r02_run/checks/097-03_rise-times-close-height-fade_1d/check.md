---
backtest: 097-03_rise-times-close-height-fade_1d
data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.9902 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.9687 | above 0 | no |
| Lowest Sharpe, one window left out | -1.171 | above 0 | no |
| Calmar | -0.5186 | above 0.75 | no |
| Trades per day | 0.4747 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.756 % |
| Yearly return | -48.6 % (over 3.42 years) |
| Days in a position | 81 % of the days of the regime |
| Mean daily return, on days in a position | -17.70 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 114 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/097-03_rise-times-close-height-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
