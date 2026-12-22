# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | 0.017204 | -0.943 |
| w18 | 9 | 0.015125 | -15.108 |
| w19 | 2 | -0.003453 | -1.879 |
| w20 | 7 | 0.056102 | 4.54 |
| w21 | 11 | -0.031892 | -2.659 |
| w22 | 8 | 0.005204 | 43.27 |
| w23 | 6 | 0.012688 | 11.713 |
| w24 | 7 | 0.032252 | -6.235 |
| w25 | 8 | 0.033967 | 2.982 |
| w26 | 3 | 0.097537 | 3.859 |
| w27 | 4 | 0.033165 | 4.083 |
| w28 | 11 | 0.055215 | -4.421 |
| w29 | 9 | -1.4e-05 | -15.47 |
| w30 | 4 | -0.011829 | 0.457 |
| w31 | 13 | 0.005675 | 5.591 |
| w32 | 6 | -0.048761 | 0.023 |

