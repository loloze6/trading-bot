---
backtest: 031-02.b1_sharp-daily-fall-rebounds_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6588 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2674 | above 0 | no |
| Mean daily return, on days in a position | 0.0007444 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.5439 | above 0 | yes |
| Calmar | 0.3542 | above 0.75 | no |
| Trades per day | 0.5218 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.718 % |
| Yearly return | +17.6 % (over 10.59 years) |
| Days in a position | 80 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-02.b1_sharp-daily-fall-rebounds_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
