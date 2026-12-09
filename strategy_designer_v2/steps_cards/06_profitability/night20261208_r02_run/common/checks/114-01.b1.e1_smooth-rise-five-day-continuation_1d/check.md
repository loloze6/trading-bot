---
backtest: 114-01.b1.e1_smooth-rise-five-day-continuation_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.649 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5643 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.481 | above 0 | yes |
| Calmar | 1.782 | above 0.75 | yes |
| Trades per day | 0.1497 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.646 % |
| Yearly return | +60.0 % (over 10.59 years) |
| Days in a position | 44 % of the days of the regime |
| Mean daily return, on days in a position | 32.41 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261208_r02_run/common/backtests/114-01.b1.e1_smooth-rise-five-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
