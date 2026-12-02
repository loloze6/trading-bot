---
backtest: 087-01_agitated-rise-scaled-burst-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7805 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.05234 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6525 | above 0 | yes |
| Calmar | 0.6503 | above 0.75 | no |
| Trades per day | 0.09924 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.434 % |
| Yearly return | +19.3 % (over 5.01 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 22.45 bps |
| Days of the regime | 15 % of the coins' days |
| Periods of the regime | 145 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/replay_night10_riseagilong_run/common/backtests/087-01_agitated-rise-scaled-burst-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
