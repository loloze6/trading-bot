# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.051446 | 1.741 |
| w16 | 0 | None | 0.0 |
| w17 | 6 | -0.079731 | -3.54 |
| w18 | 5 | 0.001969 | 0.467 |
| w19 | 11 | 0.013644 | 1.073 |
| w20 | 9 | -0.157382 | -10.223 |
| w21 | 8 | 0.020034 | -0.526 |
| w22 | 2 | -0.011269 | -1.086 |
| w23 | 4 | 0.158365 | 9.051 |
| w24 | 8 | 0.011081 | -1.935 |
| w25 | 2 | -0.019654 | -1.438 |
| w26 | 14 | -0.112968 | -10.449 |
| w27 | 2 | -0.052274 | -2.282 |
| w28 | 13 | 0.008321 | 2.396 |
| w29 | 4 | -0.02209 | -1.257 |
| w30 | 15 | 0.003218 | 3.219 |
| w31 | 12 | -0.02462 | -2.49 |
| w32 | 10 | -0.148669 | -12.329 |

