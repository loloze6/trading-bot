# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 21 | -0.005507 | -4.482 |
| w22 | 21 | 0.01371 | 9.788 |
| w23 | 23 | -0.062544 | -6.718 |
| w24 | 23 | -0.047463 | 7.003 |
| w25 | 23 | -0.061279 | -19.271 |
| w26 | 25 | -0.020295 | 2.545 |
| w27 | 24 | 0.011403 | -0.81 |
| w28 | 22 | 0.004997 | 7.417 |
| w29 | 22 | -0.002613 | -2.664 |
| w30 | 23 | -0.029612 | -8.296 |
| w31 | 19 | -0.011458 | 6.775 |
| w32 | 27 | -0.082794 | -8.599 |

