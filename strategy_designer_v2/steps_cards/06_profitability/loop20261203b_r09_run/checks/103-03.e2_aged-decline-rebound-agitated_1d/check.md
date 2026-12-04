---
backtest: 103-03.e2_aged-decline-rebound-agitated_1d
data: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO as BTCUSD, TRXUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, GRTUSD, ATOMUSD, LTCUSD, DOTUSD, BCHUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3303 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.04764 | above 0 | no |
| Lowest Sharpe, one window left out | -0.08844 | above 0 | no |
| Calmar | 0.1124 | above 0.75 | no |
| Trades per day | 0.0434 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.623 % |
| Yearly return | +5.5 % (over 2.62 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 4.68 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 69 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/103-03.e2_aged-decline-rebound-agitated_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
