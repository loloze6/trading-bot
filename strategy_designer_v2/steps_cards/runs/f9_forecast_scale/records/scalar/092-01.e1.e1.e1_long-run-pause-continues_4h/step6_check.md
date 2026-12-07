---
backtest: 092-01.e1.e1.e1_long-run-pause-continues_4h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 4h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.336 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2512 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.197 | above 0 | yes |
| Calmar | 0.9492 | above 0.75 | yes |
| Trades per day | 0.122 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.589 % |
| Yearly return | +15.5 % (over 10.59 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 15.66 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 465 |

- Decided by: every measure passed
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/night11_riserun_run/common/backtests/092-01.e1.e1.e1_long-run-pause-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
