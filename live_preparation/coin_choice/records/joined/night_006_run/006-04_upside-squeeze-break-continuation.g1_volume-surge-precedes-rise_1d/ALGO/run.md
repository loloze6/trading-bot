# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 31 | -0.013338 | 25.156 |
| w15 | 24 | 0.017911 | -3.406 |
| w16 | 33 | -0.032762 | 12.336 |
| w17 | 27 | 0.087733 | 12.862 |
| w18 | 21 | 0.118494 | 28.91 |
| w19 | 26 | 0.030297 | -5.182 |
| w20 | 16 | -0.066435 | -25.17 |
| w21 | 28 | -0.02046 | -23.263 |
| w22 | 25 | -0.112216 | -11.942 |
| w23 | 22 | 0.01559 | -11.268 |
| w24 | 36 | 0.06932 | 60.012 |
| w25 | 23 | 0.114016 | 14.335 |
| w26 | 14 | 0.095646 | 6.073 |
| w27 | 32 | 0.23526 | 129.738 |
| w28 | 23 | 0.09133 | 2.386 |
| w29 | 25 | 0.044595 | 9.536 |
| w30 | 25 | 0.073631 | -2.087 |
| w31 | 14 | 0.046098 | 2.392 |
| w32 | 26 | -0.110794 | -16.794 |

