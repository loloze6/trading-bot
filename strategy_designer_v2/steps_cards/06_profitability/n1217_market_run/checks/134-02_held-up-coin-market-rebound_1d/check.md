---
backtest: 134-02_held-up-coin-market-rebound_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.386 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.17 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5114 | above 0 | no |
| Calmar | -0.1201 | above 0.75 | no |
| Trades per day | 0.1829 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.948 % |
| Yearly return | -8.3 % (over 10.58 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | -5.58 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-02_held-up-coin-market-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
