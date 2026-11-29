---
backtest: 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9505 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1038 | above 0 | no |
| Mean daily return, on days in a position | 0.001767 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 0.883 | above 0 | yes |
| Calmar | 0.8788 | above 0.75 | yes |
| Trades per day | 0.3403 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.043 % |
| Yearly return | +18.5 % (over 10.59 years) |
| Days in a position | 29 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/std_time_pilot_run/common/backtests/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
