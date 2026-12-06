---
backtest: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.227 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.804 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1171 | above 0 | yes |
| Calmar | 0.0509 | above 0.75 | no |
| Trades per day | 0.1697 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.940 % |
| Yearly return | +2.5 % (over 10.59 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 3.28 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 458 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
