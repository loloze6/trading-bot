# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 28 | 0.180064 | 27.946 |
| w15 | 27 | 0.073881 | -1.943 |
| w16 | 28 | 0.019352 | 7.199 |
| w17 | 23 | -0.031789 | -4.809 |
| w18 | 20 | -0.039486 | -5.05 |
| w19 | 25 | 0.035642 | 20.686 |
| w20 | 22 | -0.001103 | -2.766 |
| w21 | 29 | -0.025157 | -4.184 |
| w22 | 16 | 0.064668 | 6.106 |
| w23 | 20 | 0.082983 | 10.219 |
| w24 | 24 | 0.053192 | 39.165 |
| w25 | 26 | 0.024186 | 5.321 |
| w26 | 27 | 0.071447 | 6.386 |
| w27 | 26 | 0.089228 | 7.762 |
| w28 | 21 | -0.04274 | -8.605 |
| w29 | 25 | 0.011357 | 13.942 |
| w30 | 23 | -0.013771 | -10.466 |
| w31 | 21 | -0.035454 | -0.673 |
| w32 | 25 | -0.170515 | -27.74 |

