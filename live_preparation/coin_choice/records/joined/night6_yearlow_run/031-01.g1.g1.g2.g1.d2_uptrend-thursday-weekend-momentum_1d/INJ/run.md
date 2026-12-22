# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 3 | 0.006593 | -0.046 |
| w20 | 2 | -0.093071 | -8.754 |
| w21 | 8 | 0.100378 | 10.676 |
| w22 | 15 | -0.01362 | 0.394 |
| w23 | 12 | 0.070317 | 4.476 |
| w24 | 15 | 0.037043 | 29.925 |
| w25 | 5 | 0.009211 | -9.918 |
| w26 | 2 | -0.108412 | -5.591 |
| w27 | 12 | 0.175961 | 19.135 |
| w28 | 0 | None | 0.0 |
| w29 | 11 | -0.152747 | -1.217 |
| w30 | 0 | 0.034837 | 0.0 |
| w31 | 2 | -0.017855 | -6.528 |
| w32 | 15 | -0.026787 | -3.733 |

