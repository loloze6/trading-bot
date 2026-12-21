---
backtest: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d
data: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC as LTCUSD, ALGOUSD, XMRUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, AVAXUSD, ADAUSD, TRXUSD, ATOMUSD, ZECUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.041 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1816 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8978 | above 0 | yes |
| Calmar | 0.8303 | above 0.75 | yes |
| Trades per day | 0.1757 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.197 % |
| Yearly return | +42.3 % (over 10.58 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | 20.96 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
