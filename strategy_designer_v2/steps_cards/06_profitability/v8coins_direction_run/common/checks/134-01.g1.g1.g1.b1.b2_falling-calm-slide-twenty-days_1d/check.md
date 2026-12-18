---
backtest: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1713 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.004212 | above 0 | no |
| Lowest Sharpe, one window left out | -0.0704 | above 0 | no |
| Calmar | 0.03216 | above 0.75 | no |
| Trades per day | 0.02353 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.917 % |
| Yearly return | +1.5 % (over 5.65 years) |
| Days in a position | 22 % of the days of the regime |
| Mean daily return, on days in a position | 3.77 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
