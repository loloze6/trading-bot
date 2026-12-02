---
backtest: 038-01_calm-scaled-weekly-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9388 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5953 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8002 | above 0 | yes |
| Calmar | 0.646 | above 0.75 | no |
| Trades per day | 0.2722 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.926 % |
| Yearly return | +32.3 % (over 6.89 years) |
| Days in a position | 63 % of the days of the regime |
| Mean daily return, on days in a position | 14.94 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 275 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/common/backtests/038-01_calm-scaled-weekly-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
