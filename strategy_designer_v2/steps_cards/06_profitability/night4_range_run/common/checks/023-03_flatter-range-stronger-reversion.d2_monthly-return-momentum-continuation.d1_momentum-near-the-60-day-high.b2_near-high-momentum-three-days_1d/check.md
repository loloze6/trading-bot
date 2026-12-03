---
backtest: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.192 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2661 | above 0 | yes |
| Mean daily return, on days in a position | 0.001102 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.039 | above 0 | yes |
| Calmar | 0.9862 | above 0.75 | yes |
| Trades per day | 0.2467 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.581 % |
| Yearly return | +37.1 % (over 10.59 years) |
| Days in a position | 90 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night4_range_run/common/backtests/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
