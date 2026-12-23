# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 44 | 0.013053 | 12.878 |
| w14 | 40 | 0.048577 | 38.735 |
| w15 | 30 | 0.065244 | 1.998 |
| w16 | 28 | -0.035446 | 3.871 |
| w17 | 30 | -0.007421 | -2.183 |
| w18 | 48 | -0.032472 | -14.29 |
| w19 | 19 | -0.049905 | -11.037 |
| w20 | 26 | -0.051571 | -1.502 |
| w21 | 20 | -0.031187 | -2.922 |
| w22 | 31 | -0.068737 | -13.597 |
| w23 | 27 | 0.126895 | 12.662 |
| w24 | 30 | 0.070827 | 18.482 |
| w25 | 24 | -0.066567 | -2.004 |
| w26 | 22 | -0.052132 | -6.758 |
| w27 | 39 | 0.011217 | 12.336 |
| w28 | 31 | 0.071595 | 0.071 |
| w29 | 38 | -0.003637 | 3.651 |
| w30 | 25 | 0.060009 | 2.284 |
| w31 | 21 | 0.102283 | 1.02 |
| w32 | 45 | -0.039988 | -3.387 |

