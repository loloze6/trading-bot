---
backtest: 117-01_heavy-volume-low-close-rebound_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5529 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6106 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4359 | above 0 | yes |
| Calmar | 0.2344 | above 0.75 | no |
| Trades per day | 0.4169 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.694 % |
| Yearly return | +13.5 % (over 10.59 years) |
| Days in a position | 75 % of the days of the regime |
| Mean daily return, on days in a position | 6.57 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 241 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/117-01_heavy-volume-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
