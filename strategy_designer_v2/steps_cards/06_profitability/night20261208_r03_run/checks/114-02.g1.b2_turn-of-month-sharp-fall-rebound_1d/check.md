---
backtest: 114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2488 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.122 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5198 | above 0 | no |
| Calmar | -0.1043 | above 0.75 | no |
| Trades per day | 0.04816 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.653 % |
| Yearly return | -3.8 % (over 4.1 years) |
| Days in a position | 9 % of the days of the regime |
| Mean daily return, on days in a position | -9.40 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 98 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
