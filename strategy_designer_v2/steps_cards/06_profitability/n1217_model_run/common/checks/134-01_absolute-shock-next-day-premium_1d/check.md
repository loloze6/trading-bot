---
backtest: 134-01_absolute-shock-next-day-premium_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9503 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1348 | above 0 | no |
| Lowest Sharpe, one window left out | 0.8177 | above 0 | yes |
| Calmar | 0.5902 | above 0.75 | no |
| Trades per day | 0.5709 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.331 % |
| Yearly return | +23.3 % (over 10.59 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 6.63 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/134-01_absolute-shock-next-day-premium_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
