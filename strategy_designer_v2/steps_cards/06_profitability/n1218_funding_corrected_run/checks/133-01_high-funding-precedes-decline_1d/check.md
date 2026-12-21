---
backtest: 133-01_high-funding-precedes-decline_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.009 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.547 | above 0 | no |
| Lowest Sharpe, one window left out | -1.166 | above 0 | no |
| Calmar | -0.3312 | above 0.75 | no |
| Trades per day | 0.2365 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.602 % |
| Yearly return | -30.0 % (over 5.95 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | -12.59 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 189 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-01_high-funding-precedes-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
