# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 44 | -0.101888 | 0.014 |
| w14 | 38 | 0.009937 | 38.123 |
| w15 | 29 | 0.058378 | 1.983 |
| w16 | 24 | -0.085438 | 7.448 |
| w17 | 28 | 0.129964 | 18.154 |
| w18 | 34 | 0.014879 | -5.93 |
| w19 | 16 | 0.061719 | 0.284 |
| w20 | 18 | -0.080113 | -25.709 |
| w21 | 20 | -0.034076 | -12.343 |
| w22 | 30 | -0.003179 | 1.68 |
| w23 | 24 | -0.005222 | -0.984 |
| w24 | 27 | -0.040152 | 16.404 |
| w25 | 28 | 0.044043 | 3.589 |
| w26 | 11 | -0.01993 | -7.097 |
| w27 | 33 | 0.02142 | 31.251 |
| w28 | 23 | -0.069391 | -8.412 |
| w29 | 33 | -0.003424 | 17.433 |
| w30 | 23 | 0.017712 | -2.966 |
| w31 | 15 | -0.159096 | -28.451 |
| w32 | 21 | 0.180764 | 57.381 |

