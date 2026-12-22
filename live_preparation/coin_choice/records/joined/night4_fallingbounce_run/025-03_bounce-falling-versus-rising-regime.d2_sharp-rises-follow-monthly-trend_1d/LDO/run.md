# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 4 | 0.063764 | -2.1 |
| w22 | 6 | -0.045223 | 23.882 |
| w23 | 8 | -0.005301 | -31.172 |
| w24 | 11 | -0.039962 | -8.389 |
| w25 | 8 | -0.016208 | -19.567 |
| w26 | 3 | 0.06635 | 7.009 |
| w27 | 7 | -0.097289 | -7.817 |
| w28 | 4 | -0.111543 | 2.164 |
| w29 | 7 | 0.077896 | 26.432 |
| w30 | 2 | 0.043237 | 2.31 |
| w31 | 6 | -0.167542 | -21.572 |
| w32 | 2 | 0.053876 | -1.204 |

