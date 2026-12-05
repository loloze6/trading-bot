---
backtest: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9409 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1594 | above 0 | no |
| Lowest Sharpe, one window left out | 0.8357 | above 0 | yes |
| Calmar | 0.9105 | above 0.75 | yes |
| Trades per day | 0.03122 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.349 % |
| Yearly return | +6.2 % (over 10.59 years) |
| Days in a position | 5 % of the days of the regime |
| Mean daily return, on days in a position | 33.69 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 291 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
