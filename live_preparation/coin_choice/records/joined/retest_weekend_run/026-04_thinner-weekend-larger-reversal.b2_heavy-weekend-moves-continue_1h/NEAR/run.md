# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 4 | 0.003973 | 5.923 |
| w23 | 6 | 0.001085 | -2.046 |
| w24 | 0 | -0.000391 | 0.0 |
| w25 | 5 | 0.04638 | 0.179 |
| w26 | 3 | 0.068054 | 5.407 |
| w27 | 4 | 0.048829 | 8.421 |
| w28 | 6 | 0.089743 | 6.773 |
| w29 | 7 | -0.001823 | -10.614 |
| w30 | 3 | -0.035776 | -10.848 |
| w31 | 4 | -0.016669 | 7.125 |
| w32 | 8 | 0.006047 | -0.907 |

