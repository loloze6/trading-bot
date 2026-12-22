# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 47 | -0.012395 | -9.077 |
| w15 | 39 | 0.012117 | 36.079 |
| w16 | 51 | 0.03264 | 335.313 |
| w17 | 40 | 0.052482 | 14.502 |
| w18 | 27 | -0.005021 | -2.549 |
| w19 | 35 | 0.003751 | -6.943 |
| w20 | 34 | 0.012589 | -13.115 |
| w21 | 27 | 0.042901 | 17.212 |
| w22 | 53 | 0.02709 | 3.592 |
| w23 | 38 | 0.016198 | 4.831 |
| w24 | 48 | 0.043711 | 41.516 |
| w25 | 49 | 0.032663 | 67.34 |
| w26 | 31 | -0.013721 | -12.265 |
| w27 | 76 | 0.007415 | 52.97 |
| w28 | 18 | 0.051897 | -3.816 |
| w29 | 62 | 0.027385 | 13.927 |
| w30 | 28 | -0.014115 | -25.188 |
| w31 | 47 | -0.012362 | -11.246 |
| w32 | 24 | 0.001284 | -22.339 |

