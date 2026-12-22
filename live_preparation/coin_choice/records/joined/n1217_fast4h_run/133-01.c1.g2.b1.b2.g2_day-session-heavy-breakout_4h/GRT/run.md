# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 31 | -0.043425 | -18.709 |
| w18 | 35 | -0.118537 | -12.647 |
| w19 | 30 | -0.003437 | -7.902 |
| w20 | 14 | -0.085917 | -12.523 |
| w21 | 28 | -0.005276 | -11.804 |
| w22 | 34 | 0.028348 | 12.702 |
| w23 | 18 | -0.054121 | -7.064 |
| w24 | 32 | -0.001373 | 0.327 |
| w25 | 25 | 0.027652 | 0.281 |
| w26 | 26 | 0.011896 | -2.474 |
| w27 | 34 | -0.022117 | 0.275 |
| w28 | 25 | 0.033695 | -0.35 |
| w29 | 27 | -0.003322 | -5.677 |
| w30 | 27 | 0.026468 | -9.307 |
| w31 | 35 | 0.00544 | -10.858 |
| w32 | 26 | 0.039614 | 1.399 |

