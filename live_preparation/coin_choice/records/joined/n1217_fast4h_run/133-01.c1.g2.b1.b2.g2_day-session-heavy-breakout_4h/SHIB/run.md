# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | 0.087869 | 10.507 |
| w21 | 20 | -0.113929 | -17.087 |
| w22 | 23 | -0.114663 | -11.222 |
| w23 | 23 | 0.056905 | -2.509 |
| w24 | 43 | -0.032891 | -7.736 |
| w25 | 27 | -0.006616 | 15.78 |
| w26 | 20 | 0.005245 | -5.569 |
| w27 | 34 | -0.012369 | 12.386 |
| w28 | 22 | 0.02775 | -4.311 |
| w29 | 33 | 0.039381 | -2.743 |
| w30 | 16 | 0.006364 | -0.049 |
| w31 | 38 | -0.034315 | -12.358 |
| w32 | 22 | 0.038693 | 11.246 |

