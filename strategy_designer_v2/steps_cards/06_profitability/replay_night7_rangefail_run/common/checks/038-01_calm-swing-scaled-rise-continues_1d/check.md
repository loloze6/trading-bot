---
backtest: 038-01_calm-swing-scaled-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8375 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.494 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6892 | above 0 | yes |
| Calmar | 0.6287 | above 0.75 | no |
| Trades per day | 0.2941 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.984 % |
| Yearly return | +28.1 % (over 6.89 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 12.78 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 275 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/038-01_calm-swing-scaled-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
