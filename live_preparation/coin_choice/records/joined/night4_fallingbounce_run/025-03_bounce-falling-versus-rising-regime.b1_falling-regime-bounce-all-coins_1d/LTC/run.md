# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 31 | -0.056795 | 2.225 |
| w2 | 31 | -0.036357 | -16.288 |
| w3 | 39 | -0.047106 | -23.573 |
| w4 | 34 | -0.092243 | -33.134 |
| w5 | 33 | -0.04321 | 45.879 |
| w6 | 26 | 0.072835 | 120.582 |
| w7 | 26 | -0.041478 | -12.888 |
| w8 | 21 | 0.133764 | 11.524 |
| w9 | 24 | 0.028929 | 25.412 |
| w10 | 30 | 0.001161 | 21.939 |
| w11 | 30 | 0.067992 | 17.556 |
| w12 | 32 | 0.020464 | 7.608 |
| w13 | 35 | 0.006769 | -46.049 |
| w14 | 32 | 0.072571 | 41.086 |
| w15 | 39 | 0.054406 | 48.639 |
| w16 | 35 | 0.010567 | 67.419 |
| w17 | 22 | -0.043485 | -12.687 |
| w18 | 28 | 0.035792 | -9.735 |
| w19 | 29 | 0.069883 | 10.977 |
| w20 | 32 | 0.145389 | 26.45 |
| w21 | 40 | 0.073709 | -33.177 |
| w22 | 32 | -0.088733 | -8.317 |
| w23 | 23 | -0.083736 | -30.283 |
| w24 | 33 | -0.061316 | -19.842 |
| w25 | 32 | -0.040025 | -6.059 |
| w26 | 35 | 0.077381 | 32.975 |
| w27 | 41 | -0.053558 | 68.109 |
| w28 | 27 | 0.081327 | -16.112 |
| w29 | 34 | 0.028142 | -9.426 |
| w30 | 28 | -0.172023 | -19.765 |
| w31 | 34 | -0.010584 | 62.932 |
| w32 | 30 | -0.183144 | -43.995 |

