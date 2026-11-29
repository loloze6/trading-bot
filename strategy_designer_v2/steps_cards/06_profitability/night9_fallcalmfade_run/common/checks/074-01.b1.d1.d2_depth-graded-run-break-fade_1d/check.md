---
backtest: 074-01.b1.d1.d2_depth-graded-run-break-fade_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3828 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6488 | above 0 | no |
| Mean daily return, on days in a position | 0.0007197 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.1441 | above 0 | yes |
| Calmar | 0.129 | above 0.75 | no |
| Trades per day | 0.05613 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.408 % |
| Yearly return | +2.7 % (over 10.59 years) |
| Days in a position | 11 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night9_fallcalmfade_run/common/backtests/074-01.b1.d1.d2_depth-graded-run-break-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
