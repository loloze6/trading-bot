# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 14 | 0.183779 | 17.981 |
| w18 | 4 | -0.113225 | -3.958 |
| w19 | 13 | 0.043955 | 3.055 |
| w20 | 9 | -0.113193 | -8.584 |
| w21 | 13 | -0.035515 | -4.545 |
| w22 | 2 | 0.021133 | 0.192 |
| w23 | 8 | -0.019004 | -2.128 |
| w24 | 8 | -0.048508 | -12.597 |
| w25 | 0 | None | 0.0 |
| w26 | 16 | 0.110209 | 9.311 |
| w27 | 4 | -0.079197 | -3.413 |
| w28 | 13 | 0.026209 | 2.581 |
| w29 | 3 | -0.052443 | -2.08 |
| w30 | 18 | -0.007822 | 1.121 |
| w31 | 17 | 0.029073 | 1.222 |
| w32 | 10 | 0.060092 | 5.28 |

