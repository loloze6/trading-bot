---
backtest: 031-01.b2.b1_long-up-streaks-ten-day-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.009 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1756 | above 0 | yes |
| Mean daily return, on days in a position | 0.00113 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.8727 | above 0 | yes |
| Calmar | 0.6132 | above 0.75 | no |
| Trades per day | 0.1063 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.099 % |
| Yearly return | +38.4 % (over 10.26 years) |
| Days in a position | 98 % of the coins' days |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-01.b2.b1_long-up-streaks-ten-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
