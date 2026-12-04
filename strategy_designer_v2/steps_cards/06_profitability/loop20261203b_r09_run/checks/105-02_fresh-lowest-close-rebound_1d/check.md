---
backtest: 105-02_fresh-lowest-close-rebound_1d
data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5051 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1012 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2244 | above 0 | yes |
| Calmar | 0.2999 | above 0.75 | no |
| Trades per day | 0.2107 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.275 % |
| Yearly return | +14.0 % (over 2.81 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 6.08 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 80 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/105-02_fresh-lowest-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
