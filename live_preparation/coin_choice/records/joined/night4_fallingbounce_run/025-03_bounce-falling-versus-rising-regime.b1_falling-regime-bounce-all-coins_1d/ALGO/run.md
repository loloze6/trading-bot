# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 29 | 0.043137 | 60.242 |
| w15 | 29 | -0.021585 | -4.243 |
| w16 | 27 | 0.002317 | 103.841 |
| w17 | 37 | 0.09976 | -19.37 |
| w18 | 33 | -0.080567 | 3.763 |
| w19 | 23 | 0.034547 | 24.55 |
| w20 | 26 | 0.01348 | 19.251 |
| w21 | 26 | 0.068166 | -41.053 |
| w22 | 27 | -0.219453 | -33.177 |
| w23 | 22 | 0.094603 | 90.598 |
| w24 | 42 | -0.052843 | 3.207 |
| w25 | 29 | 0.128285 | 8.766 |
| w26 | 32 | 0.051991 | 11.86 |
| w27 | 38 | 0.154451 | 247.272 |
| w28 | 26 | 0.096519 | 5.936 |
| w29 | 24 | 0.046065 | 49.073 |
| w30 | 24 | -0.033104 | -12.126 |
| w31 | 28 | -0.08005 | 9.74 |
| w32 | 29 | -0.088518 | -24.023 |

