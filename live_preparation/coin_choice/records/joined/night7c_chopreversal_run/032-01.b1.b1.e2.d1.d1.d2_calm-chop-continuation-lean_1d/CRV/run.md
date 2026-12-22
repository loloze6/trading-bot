# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | -0.060915 | -2.138 |
| w18 | 37 | 0.002264 | 11.979 |
| w19 | 32 | 0.058559 | -39.932 |
| w20 | 31 | -0.006474 | -20.867 |
| w21 | 37 | -0.198545 | -39.165 |
| w22 | 28 | 0.053591 | 6.413 |
| w23 | 25 | 0.167451 | 23.744 |
| w24 | 27 | 0.013044 | 7.757 |
| w25 | 28 | -0.050176 | 14.975 |
| w26 | 39 | 0.001028 | -3.859 |
| w27 | 37 | 0.053796 | -11.05 |
| w28 | 39 | -0.11192 | -15.177 |
| w29 | 37 | 0.056703 | 30.678 |
| w30 | 39 | -0.10291 | -35.436 |
| w31 | 30 | -0.069044 | 14.584 |
| w32 | 34 | 0.070044 | -1.444 |

