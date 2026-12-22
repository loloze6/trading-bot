# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 28 | -0.043541 | 21.782 |
| w23 | 37 | -0.004061 | -33.882 |
| w24 | 35 | -0.185433 | -14.421 |
| w25 | 43 | -0.015002 | -45.04 |
| w26 | 38 | 0.064976 | 13.597 |
| w27 | 37 | -0.132943 | -11.497 |
| w28 | 39 | -0.082613 | -9.818 |
| w29 | 29 | 0.173088 | 29.175 |
| w30 | 34 | -0.05171 | 2.952 |
| w31 | 30 | 0.026683 | 20.317 |
| w32 | 25 | 0.148408 | 24.682 |

