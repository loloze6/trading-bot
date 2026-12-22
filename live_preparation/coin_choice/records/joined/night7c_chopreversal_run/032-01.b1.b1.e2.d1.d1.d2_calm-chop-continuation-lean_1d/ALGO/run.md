# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 36 | -0.106775 | -26.32 |
| w16 | 32 | -0.034108 | -10.722 |
| w17 | 41 | -0.088315 | 27.273 |
| w18 | 36 | -0.005172 | 32.353 |
| w19 | 35 | -0.029241 | 17.439 |
| w20 | 42 | 0.040789 | -11.579 |
| w21 | 34 | 0.029091 | -23.014 |
| w22 | 28 | 0.026441 | -9.623 |
| w23 | 30 | -0.064942 | -15.553 |
| w24 | 35 | 0.044906 | 51.321 |
| w25 | 30 | -0.077737 | -2.764 |
| w26 | 34 | 0.02809 | -1.51 |
| w27 | 29 | 0.036837 | -11.434 |
| w28 | 37 | -0.044213 | -1.739 |
| w29 | 28 | 0.103335 | -16.369 |
| w30 | 40 | -0.069712 | -2.245 |
| w31 | 35 | 0.014222 | -30.332 |
| w32 | 49 | -0.099851 | -53.912 |

