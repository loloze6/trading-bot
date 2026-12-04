---
backtest: 102-02_pullback-share-toward-mean_1d
data: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, ADAUSD, XRPUSD, ZECUSD, INJUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2769 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7094 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4791 | above 0 | no |
| Calmar | -0.2228 | above 0.75 | no |
| Trades per day | 0.2852 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.737 % |
| Yearly return | -13.7 % (over 4.01 years) |
| Days in a position | 88 % of the days of the regime |
| Mean daily return, on days in a position | -2.85 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/102-02_pullback-share-toward-mean_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
