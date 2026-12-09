---
backtest: 114-02.b1.b1.b1_month-end-volume-more-coins_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1675 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.7673 | above 0 | no |
| Lowest Sharpe, one window left out | 0.03642 | above 0 | yes |
| Calmar | 0.06347 | above 0.75 | no |
| Trades per day | 0.03036 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.649 % |
| Yearly return | +1.3 % (over 10.25 years) |
| Days in a position | 9 % of the days of the regime |
| Mean daily return, on days in a position | 6.43 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 231 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b1.b1.b1_month-end-volume-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
