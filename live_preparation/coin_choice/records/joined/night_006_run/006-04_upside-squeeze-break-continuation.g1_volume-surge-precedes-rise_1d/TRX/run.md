# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.016774 | 4.01 |
| w16 | 41 | -0.003898 | 31.413 |
| w17 | 16 | 0.065236 | 7.437 |
| w18 | 20 | 0.088585 | 8.49 |
| w19 | 23 | -0.16315 | -25.389 |
| w20 | 20 | 0.052092 | 2.299 |
| w21 | 21 | -0.127911 | -25.934 |
| w22 | 24 | 0.118958 | 21.166 |
| w23 | 30 | -0.198768 | -24.324 |
| w24 | 40 | 0.071102 | 32.677 |
| w25 | 38 | -0.070486 | -6.74 |
| w26 | 31 | 0.062481 | 21.54 |
| w27 | 27 | -0.095724 | 32.761 |
| w28 | 29 | 0.056614 | 3.094 |
| w29 | 28 | 0.034209 | 17.214 |
| w30 | 34 | -0.020324 | -10.832 |
| w31 | 33 | -0.053381 | -2.962 |
| w32 | 37 | -0.092483 | -13.403 |

