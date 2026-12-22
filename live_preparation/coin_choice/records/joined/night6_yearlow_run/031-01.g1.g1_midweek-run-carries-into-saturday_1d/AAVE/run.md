# Backtest of 031-01.g1.g1_midweek-run-carries-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1_midweek-run-carries-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 13 | -0.002728 | -3.167 |
| w18 | 15 | -0.016215 | -4.074 |
| w19 | 17 | 0.059048 | 4.46 |
| w20 | 14 | 0.07747 | 7.23 |
| w21 | 15 | -0.0281 | -3.639 |
| w22 | 16 | 0.021962 | 1.289 |
| w23 | 15 | -0.016943 | -5.2 |
| w24 | 17 | -0.027368 | 0.402 |
| w25 | 13 | 0.068665 | 4.313 |
| w26 | 16 | -0.122518 | -14.66 |
| w27 | 16 | 0.055947 | 3.837 |
| w28 | 13 | -0.025928 | -2.816 |
| w29 | 16 | 0.133518 | 12.712 |
| w30 | 14 | -0.049505 | -5.951 |
| w31 | 15 | -0.054553 | -7.905 |
| w32 | 17 | 0.029583 | 0.393 |

