# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 24 | 0.005237 | -11.955 |
| w20 | 27 | 0.026816 | -8.866 |
| w21 | 14 | -0.011748 | -52.121 |
| w22 | 44 | 0.004387 | 14.492 |
| w23 | 37 | 0.006356 | -8.026 |
| w24 | 68 | 0.042869 | 48.174 |
| w25 | 71 | 0.030376 | 23.454 |
| w26 | 39 | -0.012358 | -15.017 |
| w27 | 73 | 0.014744 | 53.425 |
| w28 | 27 | 0.039176 | -3.221 |
| w29 | 65 | 0.009403 | 23.734 |
| w30 | 32 | -0.00768 | -17.435 |
| w31 | 40 | -0.011385 | -16.838 |
| w32 | 42 | -0.002039 | 0.948 |

