---
backtest: 097-03.b1_swing-jump-decline-more-coins_1d
data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5366 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.8469 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6837 | above 0 | no |
| Calmar | -0.2654 | above 0.75 | no |
| Trades per day | 0.1312 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.704 % |
| Yearly return | -20.4 % (over 4.4 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | -8.38 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 99 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-03.b1_swing-jump-decline-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
