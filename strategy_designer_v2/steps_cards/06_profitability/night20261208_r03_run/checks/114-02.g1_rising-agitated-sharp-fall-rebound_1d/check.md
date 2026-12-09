---
backtest: 114-02.g1_rising-agitated-sharp-fall-rebound_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7404 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1327 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4483 | above 0 | yes |
| Calmar | 0.4677 | above 0.75 | no |
| Trades per day | 0.411 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.881 % |
| Yearly return | +22.4 % (over 4.1 years) |
| Days in a position | 74 % of the days of the regime |
| Mean daily return, on days in a position | 9.91 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 98 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1_rising-agitated-sharp-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
