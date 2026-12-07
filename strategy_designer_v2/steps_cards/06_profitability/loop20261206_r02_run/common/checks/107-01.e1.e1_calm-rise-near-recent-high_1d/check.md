---
backtest: 107-01.e1.e1_calm-rise-near-recent-high_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.125 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6996 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.921 | above 0 | yes |
| Calmar | 4.205 | above 0.75 | yes |
| Trades per day | 0.2399 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.290 % |
| Yearly return | +212.9 % (over 4.79 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 39.26 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 180 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/107-01.e1.e1_calm-rise-near-recent-high_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
