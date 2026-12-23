# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 26 | -0.033941 | -11.381 |
| w20 | 18 | -0.051425 | -4.449 |
| w21 | 26 | -0.044881 | -3.765 |
| w22 | 25 | -0.085144 | -2.817 |
| w23 | 26 | 0.062605 | 10.746 |
| w24 | 39 | 0.007741 | 23.691 |
| w25 | 34 | -0.091235 | -7.489 |
| w26 | 30 | -0.006518 | 2.358 |
| w27 | 34 | -0.037563 | 4.653 |
| w28 | 40 | 0.080777 | 5.842 |
| w29 | 44 | 0.025658 | 12.813 |
| w30 | 27 | 0.015668 | -1.783 |
| w31 | 23 | 0.063492 | -2.128 |
| w32 | 37 | 0.040644 | 9.849 |

