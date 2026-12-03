---
backtest: 031-01.b1.b2.b2.e1_20-day-trend-carries-ten-days_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.366 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3345 | above 0 | yes |
| Mean daily return, on days in a position | 0.002129 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.218 | above 0 | yes |
| Calmar | 1.009 | above 0.75 | yes |
| Trades per day | 0.1569 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.870 % |
| Yearly return | +52.9 % (over 10.59 years) |
| Days in a position | 63 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night6_indecision_run/common/backtests/031-01.b1.b2.b2.e1_20-day-trend-carries-ten-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
