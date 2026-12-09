---
backtest: 114-02.g1.g1_wide-week-in-calm-decline_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1794 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.2875 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4608 | above 0 | no |
| Calmar | -0.2218 | above 0.75 | no |
| Trades per day | 0.3776 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.691 % |
| Yearly return | -20.1 % (over 5.1 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -2.55 bps |
| Days of the regime | 25 % of the coins' days |
| Periods of the regime | 159 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-02.g1.g1_wide-week-in-calm-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
