# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 30 | 0.032583 | 18.608 |
| w11 | 18 | 0.022932 | -2.604 |
| w12 | 23 | -0.11203 | -20.279 |
| w13 | 36 | -0.005718 | 6.973 |
| w14 | 25 | 0.116106 | 35.112 |
| w15 | 23 | 0.11232 | 33.001 |
| w16 | 29 | 0.089914 | 43.35 |
| w17 | 27 | 0.03846 | 17.078 |
| w18 | 25 | -0.035438 | -14.323 |
| w19 | 28 | -0.053405 | -14.504 |
| w20 | 28 | -0.096399 | -22.591 |
| w21 | 26 | 0.100578 | 3.422 |
| w22 | 36 | -0.005864 | 10.202 |
| w23 | 16 | -0.2228 | -36.548 |
| w24 | 39 | 0.08645 | 84.144 |
| w25 | 25 | 0.089612 | 7.973 |
| w26 | 25 | 0.09238 | 6.785 |
| w27 | 25 | 0.333418 | 148.028 |
| w28 | 24 | -0.117536 | -9.234 |
| w29 | 32 | 0.091286 | 19.01 |
| w30 | 34 | 0.014254 | -10.909 |
| w31 | 19 | 0.003002 | -5.463 |
| w32 | 39 | -0.242816 | -51.479 |

