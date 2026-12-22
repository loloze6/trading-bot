# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 24 | 0.004263 | 11.243 |
| w18 | 18 | -0.138341 | -2.888 |
| w19 | 49 | -0.040381 | -17.542 |
| w20 | 36 | -0.054176 | -16.496 |
| w21 | 47 | -0.120948 | -0.153 |
| w22 | 29 | -0.039514 | -10.237 |
| w23 | 36 | 0.141922 | 26.893 |
| w24 | 32 | 0.159853 | 66.782 |
| w25 | 21 | -0.019237 | -12.071 |
| w26 | 37 | 0.065546 | 9.359 |
| w27 | 33 | 0.024501 | -22.982 |
| w28 | 43 | -0.153101 | -6.545 |
| w29 | 31 | -0.06 | -35.846 |
| w30 | 40 | 0.001573 | -23.877 |
| w31 | 26 | 0.027573 | 3.609 |
| w32 | 35 | 0.01782 | 8.044 |

