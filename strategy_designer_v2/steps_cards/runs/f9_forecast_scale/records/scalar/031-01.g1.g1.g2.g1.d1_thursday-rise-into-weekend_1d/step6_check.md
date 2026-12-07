---
backtest: 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.243 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1582 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.088 | above 0 | yes |
| Calmar | 0.9919 | above 0.75 | yes |
| Trades per day | 0.08988 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.758 % |
| Yearly return | +18.5 % (over 10.59 years) |
| Days in a position | 18 % of the days of the regime |
| Mean daily return, on days in a position | 27.96 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: every measure passed
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
