---
backtest: 058-01_calm-range-top-drifts-down_1d
data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6947 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.6733 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8839 | above 0 | no |
| Calmar | -0.42 | above 0.75 | no |
| Trades per day | 0.2844 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.525 % |
| Yearly return | -36.7 % (over 3.42 years) |
| Days in a position | 60 % of the days of the regime |
| Mean daily return, on days in a position | -15.31 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 114 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/058-01_calm-range-top-drifts-down_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
