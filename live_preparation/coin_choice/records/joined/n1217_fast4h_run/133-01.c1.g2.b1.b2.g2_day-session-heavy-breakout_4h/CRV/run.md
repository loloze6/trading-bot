# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 30 | 0.026614 | 15.068 |
| w17 | 35 | 0.017466 | -1.103 |
| w18 | 38 | -0.020625 | 4.827 |
| w19 | 28 | -0.032212 | -3.875 |
| w20 | 35 | 0.095293 | 13.578 |
| w21 | 23 | 0.017494 | 8.781 |
| w22 | 20 | -0.036601 | -4.912 |
| w23 | 17 | 0.011432 | -4.703 |
| w24 | 25 | -0.031845 | -6.709 |
| w25 | 22 | -0.024984 | -2.425 |
| w26 | 19 | -0.03427 | -1.931 |
| w27 | 37 | -0.003288 | 3.504 |
| w28 | 23 | -0.009766 | -3.571 |
| w29 | 23 | -0.011487 | 2.123 |
| w30 | 28 | 0.01265 | -4.612 |
| w31 | 20 | -0.025016 | -7.379 |
| w32 | 34 | 0.006751 | 9.74 |

