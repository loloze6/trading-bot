---
backtest: 036-01.g1.e3_aged-agitated-decline-rebound_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, LDOUSD, DOTUSD, ATOMUSD, TRXUSD, ETHUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4281 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1007 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2264 | above 0 | yes |
| Calmar | 0.1468 | above 0.75 | no |
| Trades per day | 0.06045 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.885 % |
| Yearly return | +8.8 % (over 2.52 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 6.55 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 57 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1.e3_aged-agitated-decline-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
