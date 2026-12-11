---
backtest: 126-02.e3.e1_heavy-day-move-size-continues_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.671 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3425 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.371 | above 0 | yes |
| Calmar | 2.725 | above 0.75 | yes |
| Trades per day | 0.06271 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.003 % |
| Yearly return | +76.7 % (over 3.88 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | 88.88 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 110 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02.e3.e1_heavy-day-move-size-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
