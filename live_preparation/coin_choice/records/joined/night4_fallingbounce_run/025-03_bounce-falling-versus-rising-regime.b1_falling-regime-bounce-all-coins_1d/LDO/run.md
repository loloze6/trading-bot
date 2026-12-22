# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | 0.005931 | 13.138 |
| w22 | 32 | -0.03193 | -33.477 |
| w23 | 21 | -0.028166 | 0.017 |
| w24 | 31 | -0.223789 | -19.939 |
| w25 | 30 | 0.060407 | 39.072 |
| w26 | 24 | 0.025553 | 0.241 |
| w27 | 32 | -0.074276 | 8.423 |
| w28 | 26 | 0.149358 | -6.333 |
| w29 | 32 | 0.027502 | 23.567 |
| w30 | 30 | 0.094626 | -11.02 |
| w31 | 32 | 0.024006 | 53.888 |
| w32 | 28 | -0.18192 | -44.843 |

