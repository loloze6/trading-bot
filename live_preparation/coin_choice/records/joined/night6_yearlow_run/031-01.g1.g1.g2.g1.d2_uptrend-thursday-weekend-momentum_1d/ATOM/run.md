# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 10 | -0.040113 | 0.794 |
| w13 | 7 | 0.032982 | -10.029 |
| w14 | 17 | -0.051663 | 10.909 |
| w15 | 6 | -0.023504 | 4.742 |
| w16 | 14 | 0.168622 | 17.863 |
| w17 | 10 | 0.182666 | 35.953 |
| w18 | 10 | 0.004226 | 3.35 |
| w19 | 5 | 0.016361 | -4.352 |
| w20 | 6 | -0.060748 | -7.294 |
| w21 | 10 | 0.328625 | 16.499 |
| w22 | 8 | 0.1934 | 16.754 |
| w23 | 0 | None | 0.0 |
| w24 | 12 | -0.083878 | 7.674 |
| w25 | 6 | -0.131548 | -13.592 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.333609 | 57.926 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | -0.241089 | -11.262 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.091437 | 0.461 |
| w32 | 4 | -0.098602 | 2.446 |

