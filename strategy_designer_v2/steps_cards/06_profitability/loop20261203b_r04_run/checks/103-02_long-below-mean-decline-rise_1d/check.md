---
backtest: 103-02_long-below-mean-decline-rise_1d
data: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC as XRPUSD, ALGOUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, XMRUSD, BCHUSD, DOTUSD, TRXUSD, ADAUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3205 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2331 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1939 | above 0 | no |
| Calmar | 0.1157 | above 0.75 | no |
| Trades per day | 0.04811 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.489 % |
| Yearly return | +5.4 % (over 2.42 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 4.30 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 64 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/103-02_long-below-mean-decline-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
