# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 32 | 0.035826 | 13.758 |
| w11 | 21 | 0.010049 | 2.308 |
| w12 | 30 | 0.002425 | -1.068 |
| w13 | 36 | 0.110621 | 32.449 |
| w14 | 28 | 0.031088 | 23.139 |
| w15 | 39 | -0.01271 | 4.053 |
| w16 | 38 | -0.078705 | 2.775 |
| w17 | 44 | -0.011015 | 6.664 |
| w18 | 22 | -0.007174 | -9.142 |
| w19 | 35 | -0.011986 | -3.252 |
| w20 | 29 | -0.025369 | -7.383 |
| w21 | 10 | -0.069164 | -5.995 |
| w22 | 25 | -0.041251 | -2.514 |
| w23 | 16 | 0.118644 | 10.076 |
| w24 | 42 | 0.006605 | -13.551 |
| w25 | 30 | -0.018061 | -7.11 |
| w26 | 36 | 0.016541 | -1.188 |
| w27 | 38 | 0.007885 | 29.085 |
| w28 | 33 | 0.107132 | 6.104 |
| w29 | 30 | 0.013289 | -5.57 |
| w30 | 22 | 0.006332 | -4.595 |
| w31 | 32 | 0.037594 | -4.386 |
| w32 | 35 | -0.031766 | -4.954 |

