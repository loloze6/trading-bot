---
backtest: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d1_heavy-volume-low-close-rebound_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.064 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.03276 | above 0 | yes |
| Mean daily return, on days in a position | 0.001808 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.919 | above 0 | yes |
| Calmar | 0.8323 | above 0.75 | yes |
| Trades per day | 0.1121 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.166 % |
| Yearly return | +58.5 % (over 10.59 years) |
| Days in a position | 98 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d1_heavy-volume-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
