# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 31 | 0.023701 | 8.475 |
| w13 | 26 | 0.057975 | 3.037 |
| w14 | 33 | -0.066884 | 9.831 |
| w15 | 21 | -0.036176 | -6.34 |
| w16 | 23 | -0.018481 | -4.32 |
| w17 | 38 | -0.043001 | -7.803 |
| w18 | 35 | 0.041535 | 5.486 |
| w19 | 25 | 0.027912 | -9.413 |
| w20 | 23 | 0.00025 | -1.168 |
| w21 | 34 | 0.065338 | 3.388 |
| w22 | 28 | 0.02947 | 2.956 |
| w23 | 21 | -0.00887 | -10.27 |
| w24 | 40 | -0.03671 | -18.16 |
| w25 | 15 | -0.039391 | -4.445 |
| w26 | 19 | -0.00672 | -2.026 |
| w27 | 26 | -0.032165 | 9.449 |
| w28 | 16 | -0.009683 | -4.091 |
| w29 | 39 | 0.077031 | 9.466 |
| w30 | 20 | 0.016133 | -13.478 |
| w31 | 27 | -0.044272 | -2.266 |
| w32 | 28 | 0.065492 | -5.932 |

