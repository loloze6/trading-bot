---
backtest: 072-02.b1.g1_choppy-calm-deep-up-day-fade_1d
data: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM as BTCUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, ADAUSD, LTCUSD, GRTUSD, ALGOUSD, DOTUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.003572 | above 0 | no |
| Sharpe minus holding's Sharpe | 0.01788 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.6054 | above 0 | no |
| Calmar | -0.08501 | above 0.75 | no |
| Trades per day | 0.3252 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.905 % |
| Yearly return | -5.6 % (over 3.42 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | -0.05 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 114 |

- Decided by: failed: Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/072-02.b1.g1_choppy-calm-deep-up-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
