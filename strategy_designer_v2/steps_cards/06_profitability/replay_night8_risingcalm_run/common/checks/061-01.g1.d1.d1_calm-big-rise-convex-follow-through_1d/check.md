---
backtest: 061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7859 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6073 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5362 | above 0 | yes |
| Calmar | 0.4871 | above 0.75 | no |
| Trades per day | 0.1766 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.997 % |
| Yearly return | +33.5 % (over 4.3 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | 21.58 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 194 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
