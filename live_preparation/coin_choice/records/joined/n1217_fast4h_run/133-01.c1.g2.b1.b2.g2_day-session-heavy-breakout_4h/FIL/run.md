# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 24 | 0.033009 | 5.472 |
| w18 | 24 | 0.111367 | 8.446 |
| w19 | 22 | 0.046535 | 13.563 |
| w20 | 24 | 0.029012 | 13.419 |
| w21 | 20 | -0.062877 | -8.763 |
| w22 | 24 | 0.020988 | 0.358 |
| w23 | 16 | -0.005072 | -3.552 |
| w24 | 27 | 0.078722 | 9.623 |
| w25 | 24 | 0.038253 | 6.847 |
| w26 | 12 | -0.001717 | -3.59 |
| w27 | 37 | 0.075452 | 19.471 |
| w28 | 13 | -0.038898 | -3.307 |
| w29 | 25 | 0.087693 | -1.686 |
| w30 | 25 | 0.14215 | 9.548 |
| w31 | 22 | -0.037201 | -14.403 |
| w32 | 34 | -0.029352 | -0.257 |

