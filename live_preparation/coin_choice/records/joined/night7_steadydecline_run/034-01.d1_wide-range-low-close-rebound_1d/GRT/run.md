# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 40 | -0.042289 | -14.829 |
| w21 | 25 | 0.11744 | 5.794 |
| w22 | 45 | -0.126777 | -7.789 |
| w23 | 3 | -0.161124 | -13.404 |
| w24 | 47 | 0.124539 | 37.401 |
| w25 | 71 | -0.002344 | 0.645 |
| w26 | 60 | 0.044694 | -9.275 |
| w27 | 41 | 0.089217 | 20.828 |
| w28 | 53 | -0.042269 | -20.389 |
| w29 | 20 | -0.078337 | -11.068 |
| w30 | 43 | -0.027541 | -15.792 |
| w31 | 17 | -0.028349 | -5.338 |
| w32 | 12 | 0.073283 | 3.827 |

