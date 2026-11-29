---
backtest: 031-01.g1.g1.g1.g2_thursday-run-carries-two-days_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5543 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4773 | above 0 | no |
| Mean daily return, on days in a position | 0.0007524 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.4379 | above 0 | yes |
| Calmar | 0.2032 | above 0.75 | no |
| Trades per day | 0.1873 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.957 % |
| Yearly return | +8.8 % (over 10.59 years) |
| Days in a position | 37 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g1.g1.g2_thursday-run-carries-two-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
