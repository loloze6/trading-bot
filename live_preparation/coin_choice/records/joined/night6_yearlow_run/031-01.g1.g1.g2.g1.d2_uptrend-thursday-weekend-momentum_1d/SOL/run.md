# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 4 | 0.052945 | 3.471 |
| w20 | 0 | -0.115509 | 0.0 |
| w21 | 0 | 0.071515 | 0.0 |
| w22 | 11 | 0.213317 | 40.581 |
| w23 | 4 | 0.055249 | 2.147 |
| w24 | 18 | 0.160307 | 47.827 |
| w25 | 12 | 0.035369 | 1.916 |
| w26 | 4 | 0.069107 | 2.904 |
| w27 | 12 | -0.015455 | 2.361 |
| w28 | 3 | -0.006871 | -4.114 |
| w29 | 12 | -0.05045 | -1.254 |
| w30 | 6 | -0.197679 | -15.28 |
| w31 | 6 | 0.03055 | -3.215 |
| w32 | 6 | 0.052655 | 6.764 |

