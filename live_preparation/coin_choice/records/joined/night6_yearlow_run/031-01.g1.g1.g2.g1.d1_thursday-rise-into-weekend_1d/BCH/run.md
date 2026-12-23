# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 7 | 0.089823 | 10.829 |
| w8 | 9 | -0.010729 | 6.914 |
| w9 | 8 | 0.05239 | -2.485 |
| w10 | 15 | 0.061271 | 12.421 |
| w11 | 9 | -0.118569 | -3.417 |
| w12 | 5 | -0.122017 | -5.172 |
| w13 | 14 | 0.074296 | 3.706 |
| w14 | 10 | 0.016513 | 7.65 |
| w15 | 15 | -0.032864 | -0.538 |
| w16 | 13 | 0.091807 | 31.919 |
| w17 | 11 | 0.009684 | 5.879 |
| w18 | 5 | 0.009236 | 0.024 |
| w19 | 6 | -0.089148 | -6.76 |
| w20 | 4 | -0.010683 | -4.211 |
| w21 | 7 | 0.109935 | 3.269 |
| w22 | 12 | 0.056713 | 6.193 |
| w23 | 8 | 0.488737 | 68.673 |
| w24 | 12 | -0.146307 | -1.698 |
| w25 | 17 | 0.003622 | 45.992 |
| w26 | 8 | 0.008604 | -0.819 |
| w27 | 20 | 0.026578 | 10.066 |
| w28 | 11 | 0.046954 | -0.737 |
| w29 | 20 | -0.082047 | -19.21 |
| w30 | 17 | -0.137783 | -12.946 |
| w31 | 8 | 0.040849 | 2.915 |
| w32 | 7 | 0.071129 | 6.339 |

