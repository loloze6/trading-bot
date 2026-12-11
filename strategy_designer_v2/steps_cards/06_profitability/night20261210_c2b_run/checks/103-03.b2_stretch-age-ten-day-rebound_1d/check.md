---
backtest: 103-03.b2_stretch-age-ten-day-rebound_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5492 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.04282 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3291 | above 0 | yes |
| Calmar | 0.2992 | above 0.75 | no |
| Trades per day | 0.06401 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.863 % |
| Yearly return | +16.3 % (over 2.64 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 8.34 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 62 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/103-03.b2_stretch-age-ten-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
