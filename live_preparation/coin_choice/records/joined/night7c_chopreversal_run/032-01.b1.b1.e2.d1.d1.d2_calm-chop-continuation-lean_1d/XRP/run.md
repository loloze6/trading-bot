# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 20 | 0.038652 | 26.051 |
| w8 | 35 | 0.073551 | 26.911 |
| w9 | 23 | 0.225433 | 32.077 |
| w10 | 33 | -0.127049 | -25.703 |
| w11 | 37 | 0.040219 | 9.744 |
| w12 | 28 | 0.038401 | 9.954 |
| w13 | 25 | 0.089035 | 23.882 |
| w14 | 30 | -0.040821 | 27.336 |
| w15 | 33 | -0.04053 | 26.542 |
| w16 | 25 | -0.00313 | 26.068 |
| w17 | 34 | -0.031185 | 22.951 |
| w18 | 24 | -0.085594 | 14.18 |
| w19 | 26 | -0.046026 | 28.812 |
| w20 | 28 | 0.022797 | -22.323 |
| w21 | 35 | 0.066614 | 4.081 |
| w22 | 29 | -0.061328 | -17.375 |
| w23 | 19 | -0.007948 | -25.738 |
| w24 | 29 | -0.01894 | -13.824 |
| w25 | 39 | 0.041205 | -1.015 |
| w26 | 44 | 0.062971 | -16.399 |
| w27 | 30 | 0.033882 | -16.116 |
| w28 | 31 | 0.043826 | -9.352 |
| w29 | 28 | 0.066775 | 28.627 |
| w30 | 35 | -0.023897 | -17.88 |
| w31 | 28 | -0.018911 | 2.891 |
| w32 | 43 | 0.078736 | -29.959 |

