# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 28 | -0.019277 | -8.356 |
| w20 | 26 | 0.078183 | 39.428 |
| w21 | 25 | -0.01793 | 42.951 |
| w22 | 26 | -0.231785 | -30.822 |
| w23 | 32 | -0.104487 | -46.169 |
| w24 | 30 | 0.048644 | 28.451 |
| w25 | 28 | -0.030614 | 47.416 |
| w26 | 32 | 0.028621 | 11.646 |
| w27 | 35 | 0.156917 | 22.432 |
| w28 | 28 | 0.183234 | 30.568 |
| w29 | 34 | 0.004094 | -2.18 |
| w30 | 29 | 0.097178 | 20.021 |
| w31 | 27 | 0.013908 | 57.992 |
| w32 | 37 | -0.020777 | -65.464 |

