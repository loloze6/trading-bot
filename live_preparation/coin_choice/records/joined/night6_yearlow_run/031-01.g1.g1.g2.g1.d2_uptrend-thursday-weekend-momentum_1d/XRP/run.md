# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 14 | -0.064324 | 0.659 |
| w7 | 4 | 0.029874 | 0.7 |
| w8 | 1 | -0.004071 | -0.321 |
| w9 | 6 | -0.014905 | 1.087 |
| w10 | 3 | 0.177351 | 5.266 |
| w11 | 5 | -0.072927 | -8.604 |
| w12 | 5 | -0.070004 | -4.024 |
| w13 | 6 | -0.007156 | -9.491 |
| w14 | 11 | 0.015831 | 24.39 |
| w15 | 5 | 0.018319 | 99.674 |
| w16 | 9 | -0.031109 | 14.491 |
| w17 | 7 | 0.125826 | 16.432 |
| w18 | 2 | -0.036699 | -0.568 |
| w19 | 3 | -0.029482 | -0.188 |
| w20 | 1 | 0.005239 | -0.093 |
| w21 | 3 | 0.053199 | -1.46 |
| w22 | 13 | 0.039151 | 1.745 |
| w23 | 5 | -0.088057 | -11.339 |
| w24 | 8 | -0.048489 | -1.623 |
| w25 | 4 | -0.112553 | -11.664 |
| w26 | 4 | -0.016933 | 1.606 |
| w27 | 10 | 0.427003 | 121.333 |
| w28 | 4 | -0.037092 | -1.82 |
| w29 | 11 | 0.041136 | 6.44 |
| w30 | 0 | 0.068112 | 0.0 |
| w31 | 2 | -0.003886 | -1.294 |
| w32 | 5 | 0.122538 | 5.631 |

