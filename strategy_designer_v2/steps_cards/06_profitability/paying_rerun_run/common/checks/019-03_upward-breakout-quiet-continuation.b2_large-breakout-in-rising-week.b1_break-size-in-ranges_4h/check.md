---
backtest: 019-03_upward-breakout-quiet-continuation.b2_large-breakout-in-rising-week.b1_break-size-in-ranges_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.691 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4437 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.531 | above 0 | yes |
| Calmar | 2.154 | above 0.75 | yes |
| Trades per day | 0.2096 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.936 % |
| Yearly return | +74.7 % (over 9.93 years) |
| Days in a position | 48 % of the days of the regime |
| Mean daily return, on days in a position | 35.43 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 280 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/paying_rerun_run/common/backtests/019-03_upward-breakout-quiet-continuation.b2_large-breakout-in-rising-week.b1_break-size-in-ranges_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
