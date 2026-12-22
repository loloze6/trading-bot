# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 45 | -0.050266 | -13.367 |
| w14 | 68 | 0.155221 | 58.504 |
| w15 | 69 | 0.120377 | 34.062 |
| w16 | 85 | 0.148336 | 83.142 |
| w17 | 36 | 0.000711 | 4.207 |
| w18 | 16 | -0.039487 | -8.624 |
| w19 | 17 | -0.194051 | -20.61 |
| w20 | 44 | -0.100636 | -22.949 |
| w21 | 20 | 0.156402 | 7.925 |
| w22 | 8 | -0.012588 | 0.814 |
| w23 | 36 | -0.027771 | -9.948 |
| w24 | 33 | 0.210741 | 53.91 |
| w25 | 73 | -0.027519 | -15.962 |
| w26 | 54 | 0.08177 | 2.558 |
| w27 | 44 | 0.076962 | 40.834 |
| w28 | 88 | 0.016055 | -6.069 |
| w29 | 17 | 0.005483 | 0.757 |
| w30 | 40 | 0.043928 | -7.893 |
| w31 | 34 | -0.047239 | -12.579 |
| w32 | 28 | 0.046038 | 0.591 |

