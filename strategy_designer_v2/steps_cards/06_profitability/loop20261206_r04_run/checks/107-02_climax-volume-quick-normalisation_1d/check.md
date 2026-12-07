---
backtest: 107-02_climax-volume-quick-normalisation_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3694 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1817 | above 0 | no |
| Lowest Sharpe, one window left out | -0.0001379 | above 0 | no |
| Calmar | 0.2234 | above 0.75 | no |
| Trades per day | 0.06001 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.315 % |
| Yearly return | +6.4 % (over 2.51 years) |
| Days in a position | 23 % of the days of the regime |
| Mean daily return, on days in a position | 11.01 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/107-02_climax-volume-quick-normalisation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
