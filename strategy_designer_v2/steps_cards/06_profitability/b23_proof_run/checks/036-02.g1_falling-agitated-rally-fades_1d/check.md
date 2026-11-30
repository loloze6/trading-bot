---
backtest: 036-02.g1_falling-agitated-rally-fades_1d
data: BCH, ADA, ZEC, INJ, FIL, DOGE, CRV, AAVE, GRT, ETH, TRX, LTC as BCHUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, CRVUSD, AAVEUSD, GRTUSD, ETHUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2994 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.085 | above 0 | no |
| Mean daily return, on days in a position | -0.001512 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.4 | above 0 | no |
| Calmar | -0.0899 | above 0.75 | no |
| Trades per day | 0.009373 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.228 % |
| Yearly return | -1.4 % (over 9.92 years) |
| Days in a position | 2 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/b23_proof_run/backtests/036-02.g1_falling-agitated-rally-fades_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
