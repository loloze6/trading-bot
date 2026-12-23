# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 12 | -0.05529 | -3.259 |
| w20 | 10 | 0.0157 | 5.524 |
| w21 | 17 | -0.068952 | -3.672 |
| w22 | 4 | 0.047732 | 0.827 |
| w23 | 1 | -0.085137 | -4.298 |
| w24 | 4 | 0.000361 | -3.532 |
| w25 | 0 | None | 0.0 |
| w26 | 5 | -0.017787 | -1.857 |
| w27 | 1 | 0.007462 | -0.063 |
| w28 | 7 | 0.029035 | 1.953 |
| w29 | 0 | None | 0.0 |
| w30 | 9 | -0.008175 | 0.34 |
| w31 | 12 | -0.08704 | -4.96 |
| w32 | 7 | -0.082214 | -7.352 |

