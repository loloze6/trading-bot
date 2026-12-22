# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 31 | -0.052342 | -9.563 |
| w18 | 29 | 0.043459 | 7.112 |
| w19 | 27 | -0.066418 | 16.259 |
| w20 | 29 | 0.035273 | 19.065 |
| w21 | 27 | -0.159668 | 3.771 |
| w22 | 29 | -0.063705 | 3.531 |
| w23 | 27 | -0.029365 | 25.037 |
| w24 | 31 | -0.089712 | -49.402 |
| w25 | 21 | 0.016543 | 45.048 |
| w26 | 26 | 0.059963 | 40.048 |
| w27 | 37 | 0.087428 | 51.578 |
| w28 | 25 | 0.070752 | -8.728 |
| w29 | 29 | -0.047781 | -11.636 |
| w30 | 22 | -0.082061 | 19.836 |
| w31 | 23 | 0.099249 | 18.665 |
| w32 | 29 | -0.142371 | -44.485 |

