---
backtest: 076-02_choppy-agitated-low-close-rebound_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9703 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1193 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7396 | above 0 | yes |
| Calmar | 0.6299 | above 0.75 | no |
| Trades per day | 0.4037 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.552 % |
| Yearly return | +27.6 % (over 3.5 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 11.58 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/076-02_choppy-agitated-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
