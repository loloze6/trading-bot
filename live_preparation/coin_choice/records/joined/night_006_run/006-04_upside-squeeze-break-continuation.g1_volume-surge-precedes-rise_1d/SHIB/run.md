# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 27 | -0.079495 | -16.83 |
| w21 | 16 | 0.10142 | 8.136 |
| w22 | 19 | 0.002655 | 5.733 |
| w23 | 42 | -0.128402 | -37.257 |
| w24 | 34 | 0.044571 | 16.577 |
| w25 | 12 | 0.396857 | 166.071 |
| w26 | 18 | -0.008108 | -7.224 |
| w27 | 22 | 0.014332 | 11.492 |
| w28 | 23 | -0.027517 | -7.567 |
| w29 | 25 | -0.048151 | -11.214 |
| w30 | 31 | 0.032304 | -6.612 |
| w31 | 23 | 0.0427 | 0.927 |
| w32 | 30 | 0.077684 | 12.031 |

