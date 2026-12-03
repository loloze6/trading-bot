---
backtest: 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9631 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.09126 | above 0 | no |
| Mean daily return, on days in a position | 0.001082 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.8677 | above 0 | yes |
| Calmar | 0.7295 | above 0.75 | no |
| Trades per day | 0.2022 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.710 % |
| Yearly return | +12.9 % (over 10.59 years) |
| Days in a position | 33 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
