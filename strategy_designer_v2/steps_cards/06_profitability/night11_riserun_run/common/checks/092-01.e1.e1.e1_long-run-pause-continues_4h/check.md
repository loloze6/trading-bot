---
backtest: 092-01.e1.e1.e1_long-run-pause-continues_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.351 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2657 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.212 | above 0 | yes |
| Calmar | 1.051 | above 0.75 | yes |
| Trades per day | 0.1232 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.740 % |
| Yearly return | +19.8 % (over 10.59 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 19.89 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/common/backtests/092-01.e1.e1.e1_long-run-pause-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
