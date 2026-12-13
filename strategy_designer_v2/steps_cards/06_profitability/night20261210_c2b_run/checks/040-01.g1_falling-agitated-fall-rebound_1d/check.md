---
backtest: 040-01.g1_falling-agitated-fall-rebound_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4405 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.08199 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2635 | above 0 | yes |
| Calmar | 0.219 | above 0.75 | no |
| Trades per day | 0.4089 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.613 % |
| Yearly return | +9.2 % (over 2.81 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | 5.19 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 83 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/040-01.g1_falling-agitated-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
