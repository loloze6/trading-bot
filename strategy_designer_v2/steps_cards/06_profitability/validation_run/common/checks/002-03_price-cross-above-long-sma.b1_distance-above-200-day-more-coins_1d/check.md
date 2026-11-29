---
backtest: 002-03_price-cross-above-long-sma.b1_distance-above-200-day-more-coins_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.152 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2275 | above 0 | yes |
| Mean daily return, on days in a position | 0.002383 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.9676 | above 0 | yes |
| Calmar | 0.9635 | above 0.75 | yes |
| Trades per day | 0.08997 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.616 % |
| Yearly return | +36.2 % (over 10.59 years) |
| Days in a position | 41 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/validation_run/common/backtests/002-03_price-cross-above-long-sma.b1_distance-above-200-day-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
