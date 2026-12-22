# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 17 | -0.005895 | -9.133 |
| w18 | 17 | 0.030895 | -1.718 |
| w19 | 35 | -0.046862 | -12.439 |
| w20 | 30 | -0.017955 | -18.061 |
| w21 | 25 | -0.197184 | -32.667 |
| w22 | 25 | 0.040113 | 49.655 |
| w23 | 18 | -0.135303 | -18.361 |
| w24 | 26 | 0.045994 | 32.78 |
| w25 | 21 | 0.177595 | 37.799 |
| w26 | 22 | 0.106983 | 7.432 |
| w27 | 34 | 0.119913 | 32.562 |
| w28 | 28 | -0.067943 | -14.257 |
| w29 | 27 | 0.072753 | 7.711 |
| w30 | 21 | 0.023123 | -10.094 |
| w31 | 19 | -0.051697 | -13.012 |
| w32 | 26 | 0.049882 | 2.68 |

