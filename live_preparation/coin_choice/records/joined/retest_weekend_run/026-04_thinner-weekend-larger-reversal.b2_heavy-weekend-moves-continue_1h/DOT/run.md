# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 9 | -0.015259 | -4.125 |
| w17 | 4 | -0.010298 | -6.239 |
| w18 | 2 | 0.06345 | -5.468 |
| w19 | 2 | 0.044387 | 0.536 |
| w20 | 4 | 0.014319 | 1.759 |
| w21 | 6 | -0.003411 | 0.97 |
| w22 | 4 | 0.042364 | 4.377 |
| w23 | 4 | 0.007247 | -3.504 |
| w24 | 10 | 0.002703 | -4.426 |
| w25 | 6 | 0.007512 | -5.625 |
| w26 | 2 | -0.001346 | 0.315 |
| w27 | 6 | -0.018355 | -4.549 |
| w28 | 6 | 0.087409 | 3.168 |
| w29 | 5 | 0.006675 | -9.068 |
| w30 | 6 | 0.00467 | 1.179 |
| w31 | 2 | -0.037234 | -0.541 |
| w32 | 8 | -0.0216 | 1.13 |

