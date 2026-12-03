---
backtest: 103-03_aged-agitation-decline-rise_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.047 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3155 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7072 | above 0 | yes |
| Calmar | 1.295 | above 0.75 | yes |
| Trades per day | 0.04798 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.761 % |
| Yearly return | +34.7 % (over 2.24 years) |
| Days in a position | 95 % of the days of the regime |
| Mean daily return, on days in a position | 10.16 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 51 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/103-03_aged-agitation-decline-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
