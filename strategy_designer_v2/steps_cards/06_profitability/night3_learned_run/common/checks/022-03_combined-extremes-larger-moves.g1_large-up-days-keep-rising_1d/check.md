---
backtest: 022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.151 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1198 | above 0 | yes |
| Mean daily return, on days in a position | 0.001505 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.012 | above 0 | yes |
| Calmar | 0.8409 | above 0.75 | yes |
| Trades per day | 0.2963 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.402 % |
| Yearly return | +52.8 % (over 10.59 years) |
| Days in a position | 96 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night3_learned_run/common/backtests/022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
