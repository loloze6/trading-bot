# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 35 | -0.048822 | -2.328 |
| w23 | 25 | -0.01751 | -12.512 |
| w24 | 33 | -0.048612 | -3.19 |
| w25 | 35 | 0.020272 | 11.581 |
| w26 | 26 | 0.019608 | -2.12 |
| w27 | 25 | -0.074895 | 8.683 |
| w28 | 25 | 0.015602 | -4.575 |
| w29 | 40 | -0.055049 | -8.551 |
| w30 | 43 | 0.099401 | 6.129 |
| w31 | 25 | 0.122695 | 11.732 |
| w32 | 33 | 0.049838 | 10.107 |

