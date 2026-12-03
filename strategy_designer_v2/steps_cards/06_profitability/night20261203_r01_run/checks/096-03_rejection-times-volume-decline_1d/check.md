---
backtest: 096-03_rejection-times-volume-decline_1d
data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4946 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.8049 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8797 | above 0 | no |
| Calmar | -0.1863 | above 0.75 | no |
| Trades per day | 0.06008 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.522 % |
| Yearly return | -5.3 % (over 4.4 years) |
| Days in a position | 14 % of the days of the regime |
| Mean daily return, on days in a position | -9.73 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 99 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/096-03_rejection-times-volume-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
