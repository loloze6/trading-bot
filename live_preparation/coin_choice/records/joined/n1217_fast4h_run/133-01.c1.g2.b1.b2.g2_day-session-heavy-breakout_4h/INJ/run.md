# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 21 | -0.054098 | -10.042 |
| w20 | 16 | -0.134147 | -17.849 |
| w21 | 22 | -0.056976 | -6.703 |
| w22 | 26 | 0.012663 | 1.553 |
| w23 | 29 | -0.042531 | -9.451 |
| w24 | 47 | -0.093129 | -11.385 |
| w25 | 25 | -0.000247 | -8.231 |
| w26 | 34 | -0.052563 | -8.659 |
| w27 | 27 | -0.075483 | -7.758 |
| w28 | 27 | 0.02115 | -5.752 |
| w29 | 32 | 0.05624 | 1.196 |
| w30 | 23 | 0.025886 | -5.789 |
| w31 | 23 | -0.043126 | -5.332 |
| w32 | 49 | -0.042192 | -1.606 |

