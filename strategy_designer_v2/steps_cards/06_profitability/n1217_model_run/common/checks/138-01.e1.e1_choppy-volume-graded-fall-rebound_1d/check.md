---
backtest: 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7746 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.07257 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6771 | above 0 | yes |
| Calmar | 0.5319 | above 0.75 | no |
| Trades per day | 0.526 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.715 % |
| Yearly return | +22.2 % (over 8.05 years) |
| Days in a position | 81 % of the days of the regime |
| Mean daily return, on days in a position | 8.62 bps |
| Days of the regime | 24 % of the coins' days |
| Periods of the regime | 496 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
