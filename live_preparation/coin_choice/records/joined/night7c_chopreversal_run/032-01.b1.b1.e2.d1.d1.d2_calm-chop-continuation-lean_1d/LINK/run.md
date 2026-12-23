# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 15 | -0.083103 | 64.532 |
| w15 | 40 | -0.055703 | -27.257 |
| w16 | 33 | -0.145133 | 22.023 |
| w17 | 34 | 0.03425 | 17.505 |
| w18 | 36 | -0.09652 | 2.91 |
| w19 | 31 | 0.033109 | -1.412 |
| w20 | 28 | -0.143462 | -12.883 |
| w21 | 35 | -0.053041 | -18.401 |
| w22 | 40 | -0.08574 | -9.137 |
| w23 | 31 | 0.137714 | 35.031 |
| w24 | 26 | 0.009067 | 20.93 |
| w25 | 38 | -0.048198 | -39.999 |
| w26 | 34 | 0.053998 | -12.508 |
| w27 | 37 | -0.090203 | -27.38 |
| w28 | 36 | -0.057744 | -8.401 |
| w29 | 26 | 0.109403 | 14.792 |
| w30 | 31 | 0.029802 | 15.866 |
| w31 | 39 | -0.107482 | 11.358 |
| w32 | 28 | 0.177177 | 56.914 |

