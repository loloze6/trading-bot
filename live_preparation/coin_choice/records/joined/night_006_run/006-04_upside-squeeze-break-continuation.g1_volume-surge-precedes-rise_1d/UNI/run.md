# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.103018 | 10.453 |
| w18 | 32 | -0.066382 | -19.417 |
| w19 | 21 | -0.05752 | -14.999 |
| w20 | 32 | 0.020491 | -3.567 |
| w21 | 32 | 0.083347 | 3.466 |
| w22 | 27 | -0.118507 | -13.784 |
| w23 | 23 | -0.020148 | -10.237 |
| w24 | 31 | -0.057054 | 12.108 |
| w25 | 19 | 0.076001 | 23.098 |
| w26 | 16 | 0.018861 | -0.752 |
| w27 | 31 | -0.029975 | 9.361 |
| w28 | 22 | 0.048345 | -1.837 |
| w29 | 33 | -0.119404 | -8.499 |
| w30 | 27 | 0.090252 | 16.523 |
| w31 | 15 | 0.079968 | 3.323 |
| w32 | 36 | -0.180651 | -15.91 |

