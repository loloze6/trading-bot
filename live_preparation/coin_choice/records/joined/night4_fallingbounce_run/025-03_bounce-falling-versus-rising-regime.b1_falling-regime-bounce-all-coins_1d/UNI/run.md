# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 29 | -0.180092 | -36.284 |
| w18 | 31 | 0.062342 | 39.234 |
| w19 | 21 | 0.045445 | 34.704 |
| w20 | 27 | -0.041745 | -13.57 |
| w21 | 34 | -0.036177 | 21.185 |
| w22 | 30 | -0.15102 | -34.766 |
| w23 | 28 | 0.041878 | -11.567 |
| w24 | 31 | 0.089493 | 4.046 |
| w25 | 31 | -0.024325 | -3.749 |
| w26 | 26 | -0.012756 | -14.671 |
| w27 | 35 | 0.120198 | 44.013 |
| w28 | 22 | 0.09704 | 22.069 |
| w29 | 31 | 0.10327 | -1.987 |
| w30 | 23 | -0.259669 | -32.763 |
| w31 | 24 | 0.08841 | 37.092 |
| w32 | 31 | -0.060819 | -29.152 |

