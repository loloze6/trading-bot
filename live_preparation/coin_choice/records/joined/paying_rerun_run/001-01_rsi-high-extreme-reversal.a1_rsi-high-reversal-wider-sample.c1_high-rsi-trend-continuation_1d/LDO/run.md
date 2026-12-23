# Backtest of 001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 201 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | 0.062304 | 24.992 |
| w23 | 27 | -0.163634 | -20.845 |
| w24 | 44 | -0.118841 | -3.594 |
| w25 | 44 | -0.06495 | -16.478 |
| w26 | 23 | -0.048983 | -9.491 |
| w27 | 36 | -0.050821 | -1.815 |
| w28 | 20 | -0.159152 | -11.929 |
| w29 | 30 | 0.026548 | 16.111 |
| w30 | 8 | -0.118149 | -5.982 |
| w31 | 27 | -0.073662 | -14.011 |
| w32 | 26 | 0.048927 | 9.599 |

