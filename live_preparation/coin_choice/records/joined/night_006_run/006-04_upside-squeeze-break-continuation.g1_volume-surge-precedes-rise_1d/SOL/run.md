# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 29 | 0.031737 | -6.049 |
| w20 | 24 | 0.140512 | 6.345 |
| w21 | 41 | -0.179095 | -60.844 |
| w22 | 31 | 0.191665 | 31.174 |
| w23 | 33 | -0.18041 | -26.327 |
| w24 | 39 | 0.052386 | 94.242 |
| w25 | 25 | 0.059102 | 11.727 |
| w26 | 24 | 0.024741 | 1.818 |
| w27 | 26 | 0.158109 | 42.678 |
| w28 | 25 | 0.072582 | 9.761 |
| w29 | 41 | -0.06951 | -4.196 |
| w30 | 38 | 0.12269 | 8.014 |
| w31 | 23 | -0.184988 | -37.072 |
| w32 | 26 | 0.040926 | 10.734 |

