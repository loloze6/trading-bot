---
backtest: 114-02.g1_quiet-pause-in-decline-resumes_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4583 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.6687 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6056 | above 0 | no |
| Calmar | -0.2676 | above 0.75 | no |
| Trades per day | 0.3336 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.198 % |
| Yearly return | -24.6 % (over 6.95 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | -5.28 bps |
| Days of the regime | 43 % of the coins' days |
| Periods of the regime | 218 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-02.g1_quiet-pause-in-decline-resumes_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
