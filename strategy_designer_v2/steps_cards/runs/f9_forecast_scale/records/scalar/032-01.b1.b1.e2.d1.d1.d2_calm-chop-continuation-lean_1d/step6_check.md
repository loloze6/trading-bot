---
backtest: 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.027 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.0967 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9177 | above 0 | yes |
| Calmar | 0.8066 | above 0.75 | yes |
| Trades per day | 0.2501 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.513 % |
| Yearly return | +29.2 % (over 10.59 years) |
| Days in a position | 75 % of the days of the regime |
| Mean daily return, on days in a position | 10.87 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 446 |

- Decided by: every measure passed
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/night7c_chopreversal_run/common/backtests/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
