---
backtest: 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.356 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3695 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.18 | above 0 | yes |
| Calmar | 1.185 | above 0.75 | yes |
| Trades per day | 0.1654 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.107 % |
| Yearly return | +59.2 % (over 10.59 years) |
| Days in a position | 56 % of the days of the regime |
| Mean daily return, on days in a position | 26.88 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 464 |

- Decided by: every measure passed
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/paying_rerun_run/common/backtests/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
