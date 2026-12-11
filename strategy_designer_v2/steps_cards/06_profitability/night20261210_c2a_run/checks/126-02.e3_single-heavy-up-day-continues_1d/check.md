---
backtest: 126-02.e3_single-heavy-up-day-continues_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.677 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3484 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.398 | above 0 | yes |
| Calmar | 2.881 | above 0.75 | yes |
| Trades per day | 0.05971 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.059 % |
| Yearly return | +79.5 % (over 3.88 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | 88.41 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 110 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02.e3_single-heavy-up-day-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
