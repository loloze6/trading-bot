---
backtest: 002-03_price-cross-above-long-sma.d1_above-average-drift-near-highs.e1_near-high-drift-ten-days.g1_volatility-scaled-momentum-above-average_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.31 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3844 | above 0 | yes |
| Mean daily return, on days in a position | 0.003192 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.154 | above 0 | yes |
| Calmar | 1.34 | above 0.75 | yes |
| Trades per day | 0.1466 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.293 % |
| Yearly return | +34.2 % (over 10.59 years) |
| Days in a position | 28 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/demo_run/common/backtests/002-03_price-cross-above-long-sma.d1_above-average-drift-near-highs.e1_near-high-drift-ten-days.g1_volatility-scaled-momentum-above-average_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
