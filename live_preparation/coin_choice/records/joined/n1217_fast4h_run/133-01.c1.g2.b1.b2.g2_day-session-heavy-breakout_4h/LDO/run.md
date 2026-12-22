# Backtest of 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 4h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 27 | -0.05496 | -5.297 |
| w22 | 36 | -0.059431 | 0.667 |
| w23 | 23 | 0.055227 | 0.505 |
| w24 | 47 | -0.086789 | -1.296 |
| w25 | 29 | -0.019345 | -6.364 |
| w26 | 17 | -0.088031 | -3.54 |
| w27 | 37 | -0.021386 | 1.184 |
| w28 | 28 | 0.026444 | -0.484 |
| w29 | 36 | 0.033222 | 10.416 |
| w30 | 17 | -0.004368 | -5.441 |
| w31 | 30 | 0.20527 | 8.673 |
| w32 | 35 | -0.042011 | -11.805 |

