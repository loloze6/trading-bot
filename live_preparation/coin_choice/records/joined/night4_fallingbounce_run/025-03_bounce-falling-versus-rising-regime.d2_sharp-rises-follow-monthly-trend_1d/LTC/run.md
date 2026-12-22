# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.027498 | 20.413 |
| w2 | 4 | 0.101152 | -14.323 |
| w3 | 1 | -0.113239 | -0.875 |
| w4 | 6 | -0.14199 | -13.39 |
| w5 | 9 | 0.024477 | 26.653 |
| w6 | 12 | 0.156638 | 79.245 |
| w7 | 2 | 0.160711 | 4.692 |
| w8 | 2 | 0.115499 | 4.497 |
| w9 | 4 | -0.02187 | 0.076 |
| w10 | 7 | 0.148188 | 11.636 |
| w11 | 10 | -0.095938 | 2.048 |
| w12 | 2 | 0.058729 | 0.237 |
| w13 | 9 | 0.023073 | 8.322 |
| w14 | 7 | 0.038884 | 31.035 |
| w15 | 6 | 0.039127 | 44.554 |
| w16 | 7 | -0.094341 | 12.233 |
| w17 | 10 | -0.012367 | -1.505 |
| w18 | 5 | 0.068496 | -6.818 |
| w19 | 0 | 0.036219 | 0.0 |
| w20 | 5 | 0.171678 | 16.864 |
| w21 | 6 | 0.073826 | -20.058 |
| w22 | 4 | -0.121826 | -5.539 |
| w23 | 2 | -0.028035 | -2.715 |
| w24 | 5 | -0.196909 | -17.534 |
| w25 | 4 | 0.020965 | -23.262 |
| w26 | 3 | 0.007002 | -1.963 |
| w27 | 9 | 0.010461 | 49.932 |
| w28 | 4 | 0.016947 | 3.559 |
| w29 | 9 | -0.008966 | -1.615 |
| w30 | 5 | 0.0177 | 16.387 |
| w31 | 1 | 0.05679 | 2.324 |
| w32 | 7 | -0.116784 | -9.485 |

