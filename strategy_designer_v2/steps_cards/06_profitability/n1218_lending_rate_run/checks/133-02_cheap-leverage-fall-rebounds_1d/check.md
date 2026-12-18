---
backtest: 133-02_cheap-leverage-fall-rebounds_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, GRTUSD, CRVUSD, TRXUSD, ETHUSD, XMRUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.319 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6336 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1914 | above 0 | yes |
| Calmar | 0.1044 | above 0.75 | no |
| Trades per day | 0.2869 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.030 % |
| Yearly return | +4.4 % (over 9.59 years) |
| Days in a position | 73 % of the days of the regime |
| Mean daily return, on days in a position | 2.36 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 259 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_lending_rate_run/backtests/133-02_cheap-leverage-fall-rebounds_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
