# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 35 | -0.010244 | 1.382 |
| w18 | 32 | 0.004846 | -9.687 |
| w19 | 27 | -0.022096 | -3.358 |
| w20 | 27 | -0.021194 | 1.708 |
| w21 | 20 | -0.149067 | -12.017 |
| w22 | 34 | -0.12178 | -12.913 |
| w23 | 26 | -0.073991 | -12.958 |
| w24 | 42 | -0.071126 | 5.081 |
| w25 | 27 | -0.032027 | -4.95 |
| w26 | 25 | -0.07802 | -4.045 |
| w27 | 40 | 0.001441 | 5.095 |
| w28 | 30 | 0.012856 | -6.762 |
| w29 | 38 | -0.034206 | 3.461 |
| w30 | 14 | 0.013687 | -1.285 |
| w31 | 27 | 0.027403 | 0.3 |
| w32 | 42 | 0.008388 | 11.358 |

