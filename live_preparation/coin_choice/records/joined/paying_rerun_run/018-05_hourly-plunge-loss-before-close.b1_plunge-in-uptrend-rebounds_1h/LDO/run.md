# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 7 | 0.016989 | -20.05 |
| w22 | 72 | 0.010518 | 73.323 |
| w23 | 26 | -0.011566 | -12.166 |
| w24 | 52 | 0.041625 | 43.252 |
| w25 | 40 | 0.048849 | -7.08 |
| w26 | 33 | 0.018911 | 16.531 |
| w27 | 63 | -0.019866 | -7.98 |
| w28 | 27 | 0.010671 | 4.392 |
| w29 | 70 | 0.019496 | -8.665 |
| w30 | 12 | 0.015338 | -11.658 |
| w31 | 45 | 0.002763 | 6.254 |
| w32 | 39 | 0.003874 | -11.437 |

