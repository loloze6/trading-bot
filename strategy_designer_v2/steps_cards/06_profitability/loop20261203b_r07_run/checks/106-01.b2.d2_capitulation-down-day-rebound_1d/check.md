---
backtest: 106-01.b2.d2_capitulation-down-day-rebound_1d
data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5411 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5868 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3337 | above 0 | yes |
| Calmar | 0.2935 | above 0.75 | no |
| Trades per day | 0.2451 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.739 % |
| Yearly return | +13.4 % (over 3.32 years) |
| Days in a position | 46 % of the days of the regime |
| Mean daily return, on days in a position | 10.81 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.d2_capitulation-down-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
