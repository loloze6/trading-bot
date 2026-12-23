# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 11 | -0.024772 | 0.349 |
| w14 | 12 | 0.142166 | 15.735 |
| w15 | 6 | 0.108755 | 5.313 |
| w16 | 11 | -0.052823 | -3.173 |
| w17 | 8 | -0.055707 | -4.649 |
| w18 | 8 | 0.034954 | 1.049 |
| w19 | 4 | -0.003115 | -1.092 |
| w20 | 8 | -0.057846 | -4.082 |
| w21 | 7 | 0.012613 | -0.688 |
| w22 | 9 | 0.057288 | 5.669 |
| w23 | 7 | -0.052029 | -4.171 |
| w24 | 11 | 0.083015 | 16.162 |
| w25 | 6 | 0.030714 | 1.601 |
| w26 | 9 | 0.057559 | 2.782 |
| w27 | 10 | -0.012208 | 2.154 |
| w28 | 7 | -0.011423 | -0.975 |
| w29 | 6 | 0.177112 | 21.283 |
| w30 | 5 | 0.006312 | -0.663 |
| w31 | 9 | -0.048254 | -5.005 |
| w32 | 5 | 0.04234 | 5.791 |

