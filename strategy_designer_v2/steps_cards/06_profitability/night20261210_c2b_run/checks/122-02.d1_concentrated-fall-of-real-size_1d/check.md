---
backtest: 122-02.d1_concentrated-fall-of-real-size_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9548 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4324 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6734 | above 0 | yes |
| Calmar | 0.8801 | above 0.75 | yes |
| Trades per day | 0.3641 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.884 % |
| Yearly return | +32.2 % (over 2.81 years) |
| Days in a position | 78 % of the days of the regime |
| Mean daily return, on days in a position | 12.02 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-02.d1_concentrated-fall-of-real-size_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
