# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 35 | -0.140499 | -13.905 |
| w19 | 34 | 0.072861 | -1.436 |
| w20 | 33 | 0.187034 | 28.902 |
| w21 | 35 | -0.038204 | -28.507 |
| w22 | 33 | 0.055116 | -3.129 |
| w23 | 32 | 0.006136 | 7.973 |
| w24 | 39 | 0.049864 | 15.744 |
| w25 | 29 | -0.062215 | -16.142 |
| w26 | 39 | -0.022643 | -44.523 |
| w27 | 39 | -0.143831 | -36.541 |
| w28 | 36 | -0.074618 | -10.677 |
| w29 | 31 | -0.089095 | -31.226 |
| w30 | 32 | -0.065706 | 14.531 |
| w31 | 42 | -0.115004 | 22.953 |
| w32 | 34 | 0.109886 | -3.236 |

