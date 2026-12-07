---
backtest: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4402 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5468 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3087 | above 0 | yes |
| Calmar | 0.3788 | above 0.75 | no |
| Trades per day | 0.01758 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.213 % |
| Yearly return | +1.7 % (over 10.59 years) |
| Days in a position | 2 % of the days of the regime |
| Mean daily return, on days in a position | 24.66 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 464 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/retest_weekend_run/common/backtests/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d2_heavy-weekend-monday-morning-continuation.d2_heavy-weekend-falls-continue_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
