---
backtest: 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g1_deep-drawdown-rebound-in-downtrends.g1_two-week-momentum-continuation.g1_momentum-continuation-in-uptrends_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.265 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2104 | above 0 | yes |
| Mean daily return, on days in a position | 0.002264 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.106 | above 0 | yes |
| Calmar | 1.289 | above 0.75 | yes |
| Trades per day | 1.006 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.250 % |
| Yearly return | +31.5 % (over 10.59 years) |
| Days in a position | 37 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/retest_1h_run/common/backtests/013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g1_deep-drawdown-rebound-in-downtrends.g1_two-week-momentum-continuation.g1_momentum-continuation-in-uptrends_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
