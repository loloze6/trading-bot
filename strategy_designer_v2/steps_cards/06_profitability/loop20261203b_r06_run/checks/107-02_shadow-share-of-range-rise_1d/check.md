---
backtest: 107-02_shadow-share-of-range-rise_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3903 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.0422 | above 0 | no |
| Lowest Sharpe, one window left out | 0.01188 | above 0 | yes |
| Calmar | 0.1436 | above 0.75 | no |
| Trades per day | 0.733 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.416 % |
| Yearly return | +7.7 % (over 4.01 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 5.00 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-02_shadow-share-of-range-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
