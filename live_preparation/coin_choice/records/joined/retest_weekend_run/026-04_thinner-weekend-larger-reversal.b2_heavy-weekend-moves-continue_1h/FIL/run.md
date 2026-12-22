# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | -0.006549 | -1.636 |
| w18 | 6 | 0.062446 | -22.198 |
| w19 | 1 | 0.018434 | 2.492 |
| w20 | 9 | 0.02394 | -1.679 |
| w21 | 10 | 0.002688 | -10.005 |
| w22 | 10 | 0.046719 | -2.17 |
| w23 | 8 | 0.01583 | 0.21 |
| w24 | 10 | 0.030617 | 9.105 |
| w25 | 8 | 0.009187 | 2.486 |
| w26 | 2 | 0.092712 | 0.555 |
| w27 | 12 | 0.003692 | -8.154 |
| w28 | 11 | 0.039657 | 0.245 |
| w29 | 6 | 0.005407 | 3.136 |
| w30 | 5 | -0.004593 | -14.337 |
| w31 | 2 | -0.010927 | -6.085 |
| w32 | 5 | -0.010004 | 4.494 |

