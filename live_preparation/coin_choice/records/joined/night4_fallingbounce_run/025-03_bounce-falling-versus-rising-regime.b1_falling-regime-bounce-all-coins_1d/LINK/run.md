# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 32 | -0.039412 | 27.146 |
| w14 | 33 | 0.059546 | 93.682 |
| w15 | 35 | 0.097289 | -2.669 |
| w16 | 35 | -0.086767 | 37.637 |
| w17 | 32 | -0.125091 | -44.488 |
| w18 | 30 | 0.054707 | -8.99 |
| w19 | 26 | 0.013504 | 0.279 |
| w20 | 31 | 0.053849 | 29.017 |
| w21 | 38 | -0.184105 | -11.531 |
| w22 | 39 | -0.198636 | -27.07 |
| w23 | 23 | 0.019805 | -6.658 |
| w24 | 35 | -0.090137 | -22.923 |
| w25 | 30 | 0.005314 | 2.035 |
| w26 | 32 | -0.00173 | -5.562 |
| w27 | 42 | 0.043185 | 84.548 |
| w28 | 28 | 0.108119 | 24.619 |
| w29 | 33 | 0.07297 | 27.55 |
| w30 | 22 | -0.046065 | -18.638 |
| w31 | 33 | 0.010094 | 61.48 |
| w32 | 37 | -0.042676 | -53.363 |

