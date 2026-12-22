# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 19 | 0.036889 | 12.105 |
| w15 | 31 | -0.031233 | 0.886 |
| w16 | 28 | 0.05887 | 182.789 |
| w17 | 22 | 0.065808 | 6.637 |
| w18 | 15 | -0.127958 | -8.149 |
| w19 | 33 | -0.068953 | -2.279 |
| w20 | 29 | -0.085805 | -6.745 |
| w21 | 21 | 0.1327 | 32.418 |
| w22 | 24 | -0.047153 | -3.051 |
| w23 | 23 | -0.060138 | -7.667 |
| w24 | 25 | -0.125899 | -4.604 |
| w25 | 24 | -0.004048 | -1.222 |
| w26 | 20 | -0.000228 | -0.246 |
| w27 | 43 | -0.014715 | 26.2 |
| w28 | 33 | 0.060686 | 4.194 |
| w29 | 28 | -0.004593 | 0.875 |
| w30 | 24 | 0.027317 | -2.369 |
| w31 | 36 | 0.107371 | -1.077 |
| w32 | 27 | 0.016992 | 3.548 |

