# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 34 | 0.013129 | 6.696 |
| w23 | 21 | -0.093896 | -21.087 |
| w24 | 37 | 0.177908 | 136.83 |
| w25 | 25 | 0.016146 | 18.585 |
| w26 | 18 | 0.105757 | 10.85 |
| w27 | 17 | 0.146702 | 31.917 |
| w28 | 23 | -0.011233 | -11.087 |
| w29 | 27 | 0.029157 | 4.294 |
| w30 | 21 | 0.035173 | 2.816 |
| w31 | 28 | 0.012305 | -3.07 |
| w32 | 31 | 0.072814 | 38.355 |

