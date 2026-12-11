---
backtest: 123-02_weakness-far-from-climax-continues_1d
data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2672 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.5032 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3914 | above 0 | no |
| Calmar | -0.2099 | above 0.75 | no |
| Trades per day | 0.2205 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.200 % |
| Yearly return | -18.3 % (over 6.93 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | -3.87 bps |
| Days of the regime | 42 % of the coins' days |
| Periods of the regime | 225 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/123-02_weakness-far-from-climax-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
