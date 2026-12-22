# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 24 | 0.003706 | -2.206 |
| w21 | 17 | -0.024157 | -1.628 |
| w22 | 23 | -0.051609 | -7.9 |
| w23 | 18 | 0.069516 | -0.331 |
| w24 | 37 | 0.00137 | -1.404 |
| w25 | 25 | -0.027603 | -7.605 |
| w26 | 24 | -0.022698 | 5.073 |
| w27 | 36 | -0.027362 | 1.744 |
| w28 | 34 | -0.00214 | -7.549 |
| w29 | 25 | 0.015355 | -1.168 |
| w30 | 18 | 0.002806 | 3.553 |
| w31 | 23 | 0.030713 | -0.334 |
| w32 | 26 | 0.021842 | 2.543 |

