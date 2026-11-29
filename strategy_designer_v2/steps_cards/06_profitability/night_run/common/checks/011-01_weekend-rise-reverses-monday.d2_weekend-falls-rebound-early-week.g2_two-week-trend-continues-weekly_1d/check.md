---
backtest: 011-01_weekend-rise-reverses-monday.d2_weekend-falls-rebound-early-week.g2_two-week-trend-continues-weekly_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8656 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1659 | above 0 | no |
| Mean daily return, on days in a position | 0.0008481 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.774 | above 0 | yes |
| Calmar | 0.7542 | above 0.75 | yes |
| Trades per day | 0.5558 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.867 % |
| Yearly return | +27.8 % (over 10.59 years) |
| Days in a position | 100 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/night_run/common/backtests/011-01_weekend-rise-reverses-monday.d2_weekend-falls-rebound-early-week.g2_two-week-trend-continues-weekly_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
