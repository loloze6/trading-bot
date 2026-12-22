# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 1441 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 32 | -0.055087 | -14.783 |
| w3 | 30 | 0.027626 | -0.021 |
| w4 | 62 | -0.007285 | 78.599 |
| w5 | 56 | 0.016765 | 23.396 |
| w6 | 55 | 0.025433 | 64.758 |
| w7 | 21 | 0.000348 | 2.9 |
| w8 | 36 | 0.026472 | 1.298 |
| w9 | 18 | -0.01058 | -13.141 |
| w10 | 67 | -0.018178 | 3.914 |
| w11 | 55 | 0.011489 | 39.531 |
| w12 | 47 | -0.051008 | -25.924 |
| w13 | 58 | -0.006659 | 10.036 |
| w14 | 95 | 0.037301 | 72.636 |
| w15 | 72 | -0.021003 | 0.032 |
| w16 | 77 | 0.016769 | 63.455 |
| w17 | 43 | -0.001584 | 1.748 |
| w18 | 56 | -0.007616 | 3.766 |
| w19 | 49 | -0.0051 | 11.079 |
| w20 | 35 | -0.018485 | 6.491 |
| w21 | 27 | -0.016789 | -20.238 |
| w22 | 84 | 0.001698 | 30.029 |
| w23 | 38 | 0.014347 | -11.306 |
| w24 | 63 | 0.035796 | 40.447 |
| w25 | 57 | 0.020837 | 21.61 |
| w26 | 32 | 0.000274 | -7.199 |
| w27 | 77 | -0.006868 | -0.072 |
| w28 | 1 | 0.037979 | 6.232 |
| w29 | 71 | 0.021971 | 21.984 |
| w30 | 35 | 0.006661 | -16.711 |
| w31 | 68 | -0.018657 | -1.705 |
| w32 | 50 | 0.003643 | 14.533 |

