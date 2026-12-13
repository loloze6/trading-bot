---
backtest: 122-02_concentrated-fall-share-rebound_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.853 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3305 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.484 | above 0 | yes |
| Calmar | 0.7297 | above 0.75 | no |
| Trades per day | 0.3376 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.867 % |
| Yearly return | +27.2 % (over 2.81 years) |
| Days in a position | 78 % of the days of the regime |
| Mean daily return, on days in a position | 10.74 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-02_concentrated-fall-share-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
