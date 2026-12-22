# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 23 | -0.111999 | -22.789 |
| w20 | 28 | -0.005438 | -12.164 |
| w21 | 22 | -0.017627 | -3.924 |
| w22 | 26 | -0.066745 | 28.745 |
| w23 | 30 | -0.032371 | -4.967 |
| w24 | 32 | 0.241527 | 173.985 |
| w25 | 31 | 0.016397 | -3.546 |
| w26 | 16 | -0.052718 | -11.749 |
| w27 | 24 | 0.133475 | 28.903 |
| w28 | 44 | -0.06802 | -14.136 |
| w29 | 42 | -0.117398 | -13.974 |
| w30 | 22 | 0.087722 | 0.641 |
| w31 | 31 | -0.039392 | -13.032 |
| w32 | 25 | 0.00625 | 11.935 |

