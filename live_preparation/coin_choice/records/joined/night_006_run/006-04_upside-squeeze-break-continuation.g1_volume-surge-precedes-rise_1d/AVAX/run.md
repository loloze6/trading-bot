# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 26 | 0.098505 | -0.729 |
| w21 | 28 | -0.120056 | -25.843 |
| w22 | 18 | -0.040948 | -1.573 |
| w23 | 13 | -0.102737 | -19.69 |
| w24 | 43 | 0.117973 | 97.094 |
| w25 | 16 | 0.035504 | 1.616 |
| w26 | 30 | 0.05834 | 0.812 |
| w27 | 28 | 0.121151 | 43.655 |
| w28 | 34 | 0.016302 | -5.272 |
| w29 | 25 | -0.005834 | 2.467 |
| w30 | 24 | 0.030819 | -2.557 |
| w31 | 31 | 0.011942 | -7.627 |
| w32 | 38 | 0.020706 | -6.395 |

