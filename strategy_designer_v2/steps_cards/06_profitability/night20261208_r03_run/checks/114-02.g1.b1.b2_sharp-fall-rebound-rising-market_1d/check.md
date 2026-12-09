---
backtest: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.293 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.8484 | above 0 | no |
| Lowest Sharpe, one window left out | 0.06587 | above 0 | yes |
| Calmar | 0.05168 | above 0.75 | no |
| Trades per day | 0.4024 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.018 % |
| Yearly return | +3.8 % (over 7.2 years) |
| Days in a position | 73 % of the days of the regime |
| Mean daily return, on days in a position | 4.25 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 186 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
