# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 36 | 0.067955 | 8.098 |
| w2 | 29 | 0.110719 | 56.142 |
| w3 | 25 | 0.063756 | 44.081 |
| w4 | 23 | -0.106898 | -20.32 |
| w5 | 30 | 0.119666 | 71.857 |
| w6 | 17 | 0.133801 | 36.794 |
| w7 | 20 | -0.050564 | -12.381 |
| w8 | 32 | 0.052896 | 2.0 |
| w9 | 32 | -0.126182 | -47.552 |
| w10 | 17 | 0.026492 | 8.058 |
| w11 | 23 | 0.004064 | 14.259 |
| w12 | 22 | 0.080863 | 4.516 |
| w13 | 25 | -0.06212 | -40.279 |
| w14 | 18 | 0.064436 | 16.005 |
| w15 | 41 | -0.051013 | 29.982 |
| w16 | 20 | -0.028844 | 11.712 |
| w17 | 22 | -0.055532 | -13.061 |
| w18 | 38 | 0.005517 | -1.655 |
| w19 | 30 | 0.067621 | 7.299 |
| w20 | 22 | -0.06702 | -24.277 |
| w21 | 29 | -0.021488 | -14.465 |
| w22 | 31 | 0.260851 | 92.502 |
| w23 | 23 | 0.036468 | 1.062 |
| w24 | 41 | 0.010442 | 27.555 |
| w25 | 30 | -0.014165 | 6.169 |
| w26 | 35 | 0.139643 | 20.57 |
| w27 | 33 | 0.105089 | 38.991 |
| w28 | 32 | 0.041365 | 7.136 |
| w29 | 33 | -0.124498 | -12.855 |
| w30 | 40 | -0.037619 | -19.617 |
| w31 | 23 | -0.186925 | -44.535 |
| w32 | 25 | 0.096282 | 14.783 |

