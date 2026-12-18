---
backtest: 133-05.g3_outsized-day-then-rise_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9373 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.07744 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7985 | above 0 | yes |
| Calmar | 0.6579 | above 0.75 | no |
| Trades per day | 0.4134 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.829 % |
| Yearly return | +30.9 % (over 10.58 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 8.98 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3_outsized-day-then-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
