# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 35 | 0.103561 | 5.892 |
| w9 | 17 | -0.012653 | -13.629 |
| w10 | 26 | 0.060224 | 4.395 |
| w11 | 15 | 0.155893 | 22.439 |
| w12 | 26 | -0.149648 | -16.899 |
| w13 | 27 | 0.025571 | 11.985 |
| w14 | 29 | 0.014458 | 6.212 |
| w15 | 31 | 0.270181 | 136.804 |
| w16 | 17 | 0.050629 | 19.57 |
| w17 | 25 | 0.034507 | -0.33 |
| w18 | 28 | -0.016375 | -7.702 |
| w19 | 22 | -0.035679 | -7.372 |
| w20 | 23 | 0.056477 | -3.676 |
| w21 | 23 | -0.033771 | -14.508 |
| w22 | 31 | 0.074285 | 24.214 |
| w23 | 19 | -0.104479 | -18.239 |
| w24 | 26 | -0.011398 | 2.335 |
| w25 | 23 | 0.115592 | 19.379 |
| w26 | 29 | 0.049475 | -2.447 |
| w27 | 24 | 0.360157 | 371.153 |
| w28 | 25 | -0.018509 | -5.964 |
| w29 | 19 | 0.225045 | 60.686 |
| w30 | 18 | 0.076503 | -0.686 |
| w31 | 30 | -0.035652 | -14.714 |
| w32 | 31 | -0.133495 | -26.288 |

