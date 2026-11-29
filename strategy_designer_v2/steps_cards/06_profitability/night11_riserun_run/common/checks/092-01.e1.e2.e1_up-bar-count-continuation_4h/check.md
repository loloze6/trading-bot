---
backtest: 092-01.e1.e2.e1_up-bar-count-continuation_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.579 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3396 | above 0 | yes |
| Mean daily return, on days in a position | 0.001649 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.434 | above 0 | yes |
| Calmar | 1.685 | above 0.75 | yes |
| Trades per day | 0.241 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.020 % |
| Yearly return | +33.5 % (over 9.93 years) |
| Days in a position | 51 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/common/backtests/092-01.e1.e2.e1_up-bar-count-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
