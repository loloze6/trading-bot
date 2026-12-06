---
backtest: 064-01.g2.c1.c1_early-phase-volume-growth-falls_1d
data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.525 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.874 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7174 | above 0 | no |
| Calmar | -0.3423 | above 0.75 | no |
| Trades per day | 0.1269 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.132 % |
| Yearly return | -29.1 % (over 4.25 years) |
| Days in a position | 47 % of the days of the regime |
| Mean daily return, on days in a position | -12.46 bps |
| Days of the regime | 17 % of the coins' days |
| Periods of the regime | 96 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c1_early-phase-volume-growth-falls_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
