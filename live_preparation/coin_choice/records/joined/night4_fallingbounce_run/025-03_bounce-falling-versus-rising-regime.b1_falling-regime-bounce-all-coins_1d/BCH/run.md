# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 27 | -0.107631 | -40.371 |
| w8 | 27 | 0.16421 | 13.517 |
| w9 | 23 | -0.407762 | -53.252 |
| w10 | 26 | 0.193619 | 38.645 |
| w11 | 32 | 0.069768 | 8.641 |
| w12 | 24 | 0.005493 | -23.027 |
| w13 | 27 | -0.054897 | -13.427 |
| w14 | 31 | -0.041089 | 15.609 |
| w15 | 33 | -0.202968 | -56.059 |
| w16 | 29 | 0.141272 | 71.257 |
| w17 | 25 | -0.079643 | -36.459 |
| w18 | 29 | 0.10955 | -11.088 |
| w19 | 33 | 0.002995 | -9.07 |
| w20 | 27 | 0.015932 | -19.833 |
| w21 | 28 | 0.016409 | 21.348 |
| w22 | 28 | 0.008417 | -29.077 |
| w23 | 25 | 0.005215 | -7.059 |
| w24 | 35 | -0.090305 | -13.75 |
| w25 | 24 | 0.119391 | 78.443 |
| w26 | 29 | 0.0258 | -2.445 |
| w27 | 30 | 0.115912 | 29.745 |
| w28 | 21 | -0.037404 | -28.251 |
| w29 | 36 | -0.189983 | -11.569 |
| w30 | 31 | -0.020274 | -27.203 |
| w31 | 34 | 0.002339 | -23.05 |
| w32 | 22 | -0.244397 | -47.615 |

