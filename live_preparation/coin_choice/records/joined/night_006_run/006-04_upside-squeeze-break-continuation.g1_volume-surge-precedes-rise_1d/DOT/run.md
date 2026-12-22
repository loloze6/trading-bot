# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 27 | -0.011297 | 9.854 |
| w17 | 29 | -0.063892 | -13.451 |
| w18 | 32 | 0.06067 | 5.761 |
| w19 | 19 | 0.095481 | 3.502 |
| w20 | 31 | 0.017445 | -10.311 |
| w21 | 25 | -0.067977 | -25.42 |
| w22 | 33 | -0.015131 | 2.496 |
| w23 | 27 | -0.028957 | -13.27 |
| w24 | 42 | -0.019082 | 25.619 |
| w25 | 17 | 0.131733 | 16.966 |
| w26 | 25 | -0.001418 | -11.265 |
| w27 | 29 | 0.216676 | 83.638 |
| w28 | 24 | -0.014235 | -9.046 |
| w29 | 31 | -0.01352 | -6.502 |
| w30 | 31 | -0.066983 | -21.662 |
| w31 | 22 | -0.047424 | -12.407 |
| w32 | 28 | -0.144907 | -26.404 |

