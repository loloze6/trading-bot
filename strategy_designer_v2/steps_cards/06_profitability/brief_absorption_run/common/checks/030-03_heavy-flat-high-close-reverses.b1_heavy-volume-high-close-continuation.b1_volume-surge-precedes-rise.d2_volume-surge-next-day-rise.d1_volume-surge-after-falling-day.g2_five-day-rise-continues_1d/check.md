---
backtest: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.093 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2325 | above 0 | yes |
| Mean daily return, on days in a position | 0.001717 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.9756 | above 0 | yes |
| Calmar | 1.097 | above 0.75 | yes |
| Trades per day | 0.3059 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.788 % |
| Yearly return | +37.5 % (over 10.26 years) |
| Days in a position | 60 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
