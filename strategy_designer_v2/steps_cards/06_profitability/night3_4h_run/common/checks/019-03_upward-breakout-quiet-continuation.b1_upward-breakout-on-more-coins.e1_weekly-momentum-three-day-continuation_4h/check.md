---
backtest: 019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.e1_weekly-momentum-three-day-continuation_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.014 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2256 | above 0 | no |
| Mean daily return, on days in a position | 0.001083 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.8906 | above 0 | yes |
| Calmar | 1.064 | above 0.75 | yes |
| Trades per day | 1.159 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.037 % |
| Yearly return | +37.9 % (over 9.93 years) |
| Days in a position | 100 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/night3_4h_run/common/backtests/019-03_upward-breakout-quiet-continuation.b1_upward-breakout-on-more-coins.e1_weekly-momentum-three-day-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
