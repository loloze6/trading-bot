# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 33 | -0.190299 | -28.601 |
| w18 | 38 | -0.018059 | -0.122 |
| w19 | 27 | -0.031646 | -18.179 |
| w20 | 28 | -0.123773 | -39.362 |
| w21 | 33 | -0.092005 | 9.797 |
| w22 | 33 | -0.186191 | -45.135 |
| w23 | 26 | 0.118051 | -6.444 |
| w24 | 35 | -0.045317 | -11.688 |
| w25 | 33 | -0.034977 | -21.935 |
| w26 | 35 | -0.055256 | -26.261 |
| w27 | 33 | 0.070888 | 85.293 |
| w28 | 19 | 0.093705 | 9.039 |
| w29 | 35 | 0.065753 | -10.907 |
| w30 | 28 | 0.003046 | 18.542 |
| w31 | 31 | 0.019348 | 41.241 |
| w32 | 22 | 0.11152 | 20.147 |

