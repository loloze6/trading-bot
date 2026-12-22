# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 37 | 0.001909 | 16.518 |
| w17 | 40 | 0.058966 | 17.946 |
| w18 | 32 | 0.035721 | -7.471 |
| w19 | 29 | -0.001058 | -10.39 |
| w20 | 12 | -0.063462 | -3.654 |
| w21 | 21 | 0.056702 | 4.546 |
| w22 | 36 | -0.049321 | -6.128 |
| w23 | 16 | 0.008448 | -2.463 |
| w24 | 35 | -0.065433 | 3.273 |
| w25 | 21 | -0.045931 | -13.714 |
| w26 | 14 | 0.040238 | -4.847 |
| w27 | 31 | 0.051555 | 22.841 |
| w28 | 25 | -0.001744 | -4.903 |
| w29 | 26 | 0.016087 | -1.21 |
| w30 | 29 | 0.065748 | 2.345 |
| w31 | 25 | 0.197226 | 22.255 |
| w32 | 22 | 0.025113 | 6.483 |

