# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 33 | -0.033981 | 15.2 |
| w12 | 43 | -0.127312 | -44.588 |
| w13 | 22 | 0.06317 | 74.593 |
| w14 | 18 | 0.18127 | 66.584 |
| w15 | 37 | 0.04227 | -14.227 |
| w16 | 28 | -0.011708 | 46.96 |
| w17 | 29 | 0.04585 | 53.115 |
| w18 | 30 | -0.120254 | 15.076 |
| w19 | 37 | 0.050286 | 13.602 |
| w20 | 41 | -0.103671 | -28.133 |
| w21 | 22 | 0.017019 | 25.468 |
| w22 | 25 | 0.02511 | 2.29 |
| w23 | 29 | 0.171262 | 45.237 |
| w24 | 33 | 0.062272 | 37.013 |
| w25 | 30 | -0.032456 | -10.091 |
| w26 | 32 | -0.083375 | -1.102 |
| w27 | 34 | -0.098777 | -56.17 |
| w28 | 28 | -0.112151 | -12.951 |
| w29 | 28 | 0.04487 | 15.449 |
| w30 | 38 | 0.051481 | 11.391 |
| w31 | 32 | -0.183368 | -5.828 |
| w32 | 35 | 0.065842 | 16.969 |

