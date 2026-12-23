# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 33 | 0.037918 | 42.435 |
| w7 | 23 | 0.092493 | 2.003 |
| w8 | 26 | 0.013226 | -8.693 |
| w9 | 31 | 0.024946 | 2.091 |
| w10 | 23 | -0.011335 | -3.346 |
| w11 | 20 | 0.140776 | 27.096 |
| w12 | 20 | -0.03951 | -12.827 |
| w13 | 34 | -0.055359 | -10.87 |
| w14 | 25 | 0.166609 | 42.679 |
| w15 | 29 | 0.20526 | 158.368 |
| w16 | 20 | 0.022807 | 18.139 |
| w17 | 21 | 0.075855 | 9.389 |
| w18 | 35 | 0.045015 | 0.517 |
| w19 | 19 | -0.045349 | -11.834 |
| w20 | 32 | -0.06753 | -20.953 |
| w21 | 25 | 0.078676 | 18.425 |
| w22 | 22 | 0.012981 | 14.704 |
| w23 | 23 | -0.057881 | -6.95 |
| w24 | 26 | -0.020288 | 9.212 |
| w25 | 36 | -0.042303 | -10.477 |
| w26 | 28 | 0.163347 | 39.938 |
| w27 | 26 | 0.211491 | 143.037 |
| w28 | 23 | 0.005097 | -1.405 |
| w29 | 20 | 0.140807 | 37.178 |
| w30 | 23 | 0.038035 | -3.114 |
| w31 | 19 | -0.033212 | -16.658 |
| w32 | 33 | -0.00782 | -10.152 |

