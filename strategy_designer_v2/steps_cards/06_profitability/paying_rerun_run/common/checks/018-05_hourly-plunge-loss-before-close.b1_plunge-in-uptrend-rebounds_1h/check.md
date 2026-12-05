---
backtest: 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.243 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2594 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.097 | above 0 | yes |
| Calmar | 1.039 | above 0.75 | yes |
| Trades per day | 0.3696 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.397 % |
| Yearly return | +34.4 % (over 10.59 years) |
| Days in a position | 46 % of the days of the regime |
| Mean daily return, on days in a position | 19.76 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 444 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/paying_rerun_run/common/backtests/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
