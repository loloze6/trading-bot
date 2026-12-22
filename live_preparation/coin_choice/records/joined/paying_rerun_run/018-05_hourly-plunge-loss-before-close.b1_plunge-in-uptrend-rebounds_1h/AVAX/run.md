# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 32 | 0.015495 | -4.302 |
| w21 | 13 | -0.036183 | -23.335 |
| w22 | 60 | -0.011768 | 23.677 |
| w23 | 23 | 0.026738 | -2.134 |
| w24 | 68 | 0.028826 | 103.461 |
| w25 | 47 | 0.061546 | 18.424 |
| w26 | 25 | -0.015562 | -14.348 |
| w27 | 78 | 0.007539 | 40.461 |
| w28 | 18 | 0.030255 | 2.021 |
| w29 | 77 | 0.025444 | 21.117 |
| w30 | 26 | -4.8e-05 | -10.587 |
| w31 | 42 | -0.014046 | -19.52 |
| w32 | 37 | 0.009507 | -7.359 |

