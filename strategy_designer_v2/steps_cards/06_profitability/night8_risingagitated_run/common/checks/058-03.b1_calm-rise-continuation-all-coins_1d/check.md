---
backtest: 058-03.b1_calm-rise-continuation-all-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.052 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2064 | above 0 | yes |
| Mean daily return, on days in a position | 0.003455 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.9635 | above 0 | yes |
| Calmar | 0.6457 | above 0.75 | no |
| Trades per day | 0.05559 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.945 % |
| Yearly return | +19.0 % (over 10.59 years) |
| Days in a position | 15 % of the coins' days |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night8_risingagitated_run/common/backtests/058-03.b1_calm-rise-continuation-all-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
