---
backtest: 101-01_slip-from-high-weeks-decline_1d
data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.284 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.202 | above 0 | no |
| Lowest Sharpe, one window left out | -1.447 | above 0 | no |
| Calmar | -0.7157 | above 0.75 | no |
| Trades per day | 0.1996 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.897 % |
| Yearly return | -71.0 % (over 3.77 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | -26.68 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 88 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/101-01_slip-from-high-weeks-decline_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
