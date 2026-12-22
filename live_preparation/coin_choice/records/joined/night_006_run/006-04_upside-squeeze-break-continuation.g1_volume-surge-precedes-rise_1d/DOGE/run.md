# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 16 | 0.054353 | 28.286 |
| w15 | 25 | 0.107806 | 39.505 |
| w16 | 23 | 0.024127 | 81.575 |
| w17 | 19 | 0.082016 | 9.72 |
| w18 | 22 | -0.028838 | -6.428 |
| w19 | 33 | -0.082829 | -15.081 |
| w20 | 22 | 0.020254 | -7.998 |
| w21 | 21 | 0.244411 | 98.995 |
| w22 | 32 | -0.139884 | -15.376 |
| w23 | 17 | 0.048217 | -0.936 |
| w24 | 24 | -0.042106 | 4.092 |
| w25 | 20 | 0.227456 | 71.172 |
| w26 | 14 | 0.108426 | 11.196 |
| w27 | 27 | 0.131057 | 80.157 |
| w28 | 29 | -0.038141 | -9.226 |
| w29 | 29 | 0.045508 | 16.851 |
| w30 | 14 | -0.029663 | -8.408 |
| w31 | 22 | -0.063258 | -13.76 |
| w32 | 33 | 0.096967 | 5.388 |

