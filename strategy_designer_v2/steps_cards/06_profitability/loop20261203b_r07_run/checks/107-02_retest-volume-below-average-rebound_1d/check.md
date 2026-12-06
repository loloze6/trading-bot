---
backtest: 107-02_retest-volume-below-average-rebound_1d
data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6921 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.82 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7606 | above 0 | no |
| Calmar | -0.2876 | above 0.75 | no |
| Trades per day | 0.005128 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.073 % |
| Yearly return | -1.0 % (over 3.32 years) |
| Days in a position | 1 % of the days of the regime |
| Mean daily return, on days in a position | -19.85 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/107-02_retest-volume-below-average-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
