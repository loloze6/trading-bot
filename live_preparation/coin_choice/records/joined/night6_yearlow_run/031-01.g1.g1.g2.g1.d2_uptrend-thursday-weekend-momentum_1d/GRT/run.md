# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.081268 | 1.329 |
| w18 | 6 | 0.021666 | -3.295 |
| w19 | 3 | -0.070914 | -1.818 |
| w20 | 2 | 0.050269 | 0.17 |
| w21 | 1 | -0.093016 | -0.235 |
| w22 | 14 | 0.118388 | 36.601 |
| w23 | 1 | -0.078376 | -2.05 |
| w24 | 12 | -0.007243 | 11.339 |
| w25 | 9 | 0.020989 | 16.567 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.175166 | 22.569 |
| w28 | 0 | 0.189102 | 0.0 |
| w29 | 4 | -0.122647 | -3.609 |
| w30 | 2 | 0.020377 | 0.211 |
| w31 | 0 | None | 0.0 |
| w32 | 6 | -0.106497 | -16.363 |

