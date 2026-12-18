---
backtest: 133-05.g3.d1_outsized-rise-then-rise_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7778 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.08206 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6288 | above 0 | yes |
| Calmar | 0.4358 | above 0.75 | no |
| Trades per day | 0.2971 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.692 % |
| Yearly return | +31.2 % (over 10.58 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 11.38 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d1_outsized-rise-then-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
