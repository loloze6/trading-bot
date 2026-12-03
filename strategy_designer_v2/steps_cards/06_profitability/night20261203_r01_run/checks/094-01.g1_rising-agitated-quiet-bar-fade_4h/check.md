---
backtest: 094-01.g1_rising-agitated-quiet-bar-fade_4h
data: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO as XRPUSD, ETHUSD, ZECUSD, CRVUSD, GRTUSD, DOGEUSD, TRXUSD, XMRUSD, INJUSD, BTCUSD, ADAUSD, ALGOUSD; 4h bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.312 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.327 | above 0 | no |
| Lowest Sharpe, one window left out | -1.552 | above 0 | no |
| Calmar | -0.4376 | above 0.75 | no |
| Trades per day | 1.751 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.658 % |
| Yearly return | -37.3 % (over 4.06 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | -11.89 bps |
| Days of the regime | 18 % of the coins' days |
| Periods of the regime | 79 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/094-01.g1_rising-agitated-quiet-bar-fade_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
