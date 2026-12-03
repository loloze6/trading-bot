---
backtest: 096-02.c2_calm-uptrend-ten-day-slide-continues_1d
data: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM as BTCUSD, TRXUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AAVEUSD, INJUSD, ADAUSD, ETHUSD, ZECUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2299 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.148 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4346 | above 0 | no |
| Calmar | -0.2028 | above 0.75 | no |
| Trades per day | 0.101 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.956 % |
| Yearly return | -14.5 % (over 3.77 years) |
| Days in a position | 42 % of the days of the regime |
| Mean daily return, on days in a position | -5.65 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 88 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-02.c2_calm-uptrend-ten-day-slide-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
