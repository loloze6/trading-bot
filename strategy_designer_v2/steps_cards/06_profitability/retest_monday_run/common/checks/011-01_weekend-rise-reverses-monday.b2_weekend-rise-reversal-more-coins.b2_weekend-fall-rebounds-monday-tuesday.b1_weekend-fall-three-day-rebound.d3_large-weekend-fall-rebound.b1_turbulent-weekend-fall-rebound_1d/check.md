---
backtest: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9642 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1013 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8761 | above 0 | yes |
| Calmar | 0.8808 | above 0.75 | yes |
| Trades per day | 0.03069 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.565 % |
| Yearly return | +10.3 % (over 10.59 years) |
| Days in a position | 7 % of the days of the regime |
| Mean daily return, on days in a position | 38.38 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 330 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b1_turbulent-weekend-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
