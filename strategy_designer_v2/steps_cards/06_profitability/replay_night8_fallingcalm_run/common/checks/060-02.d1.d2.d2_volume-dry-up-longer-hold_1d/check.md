---
backtest: 060-02.d1.d2.d2_volume-dry-up-longer-hold_1d
data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.007255 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.4613 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2032 | above 0 | no |
| Calmar | -0.06821 | above 0.75 | no |
| Trades per day | 0.09122 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.422 % |
| Yearly return | -3.9 % (over 7.04 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | -0.08 bps |
| Days of the regime | 45 % of the coins' days |
| Periods of the regime | 362 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/replay_night8_fallingcalm_run/common/backtests/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
