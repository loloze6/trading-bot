# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 36 | 0.089989 | 128.249 |
| w7 | 23 | -0.102227 | -29.036 |
| w8 | 25 | 0.08022 | 16.969 |
| w9 | 22 | -0.003234 | -42.537 |
| w10 | 17 | 0.107971 | -12.709 |
| w11 | 25 | 0.061894 | 6.863 |
| w12 | 26 | -0.021289 | -1.823 |
| w13 | 32 | 0.123838 | -13.74 |
| w14 | 30 | 0.181369 | 34.882 |
| w15 | 27 | 0.089902 | -82.38 |
| w16 | 32 | 0.218157 | 94.82 |
| w17 | 34 | -0.144519 | -46.961 |
| w18 | 30 | -0.020691 | 4.281 |
| w19 | 27 | -0.047286 | -31.757 |
| w20 | 32 | 0.017868 | 11.544 |
| w21 | 31 | -0.020588 | -9.365 |
| w22 | 30 | -0.139666 | -0.345 |
| w23 | 24 | -0.067583 | -27.646 |
| w24 | 31 | -0.078568 | -34.464 |
| w25 | 29 | -0.170779 | -48.015 |
| w26 | 29 | 0.011197 | -45.758 |
| w27 | 30 | 0.253326 | 94.346 |
| w28 | 28 | -0.042893 | -17.328 |
| w29 | 28 | 0.165539 | 53.689 |
| w30 | 28 | -0.014816 | 18.928 |
| w31 | 24 | -0.062728 | 37.324 |
| w32 | 35 | -0.345344 | -56.345 |

