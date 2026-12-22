# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 26 | -0.039867 | -30.334 |
| w18 | 26 | 0.144438 | -2.87 |
| w19 | 28 | -0.053943 | -0.578 |
| w20 | 25 | 0.004739 | -31.907 |
| w21 | 25 | 0.026444 | 30.167 |
| w22 | 31 | -0.118092 | -12.771 |
| w23 | 24 | 0.188395 | 42.879 |
| w24 | 36 | -0.126695 | -30.156 |
| w25 | 25 | -0.009285 | 8.514 |
| w26 | 26 | 0.103519 | 18.471 |
| w27 | 35 | 0.085784 | 41.605 |
| w28 | 24 | 0.176117 | -26.044 |
| w29 | 32 | 0.050699 | 23.793 |
| w30 | 27 | -0.359214 | -55.808 |
| w31 | 25 | 0.024808 | 51.949 |
| w32 | 29 | -0.223681 | -20.28 |

