---
backtest: 126-02_calm-uptrend-repeated-heavy-up-days_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.685 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3561 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.448 | above 0 | yes |
| Calmar | 2.778 | above 0.75 | yes |
| Trades per day | 0.1151 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.441 % |
| Yearly return | +53.1 % (over 3.88 years) |
| Days in a position | 97 % of the days of the regime |
| Mean daily return, on days in a position | 13.12 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 110 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02_calm-uptrend-repeated-heavy-up-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
