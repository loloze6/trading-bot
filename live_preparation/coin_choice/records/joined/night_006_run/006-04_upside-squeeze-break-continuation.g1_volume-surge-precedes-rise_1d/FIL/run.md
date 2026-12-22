# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 27 | 0.002366 | -5.477 |
| w18 | 27 | 0.000741 | -12.89 |
| w19 | 25 | 0.104422 | 4.134 |
| w20 | 24 | 0.081643 | 2.783 |
| w21 | 26 | -0.048729 | -21.484 |
| w22 | 28 | -0.005111 | 11.012 |
| w23 | 24 | -0.069808 | -16.062 |
| w24 | 41 | 0.068235 | 53.787 |
| w25 | 17 | 0.143174 | 15.678 |
| w26 | 16 | 0.046524 | -2.213 |
| w27 | 30 | 0.163949 | 59.911 |
| w28 | 15 | -0.004476 | -5.403 |
| w29 | 21 | -0.076851 | -16.75 |
| w30 | 21 | 0.152127 | 37.664 |
| w31 | 17 | -0.068471 | -14.485 |
| w32 | 29 | -0.083925 | -15.404 |

