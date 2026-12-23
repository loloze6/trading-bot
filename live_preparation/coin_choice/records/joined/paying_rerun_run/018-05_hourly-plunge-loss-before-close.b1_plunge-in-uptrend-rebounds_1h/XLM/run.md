# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 43 | 0.056098 | -7.4 |
| w9 | 27 | -0.022396 | -0.727 |
| w10 | 46 | 0.000956 | -3.916 |
| w11 | 31 | 0.005508 | 3.4 |
| w12 | 39 | -0.012125 | -28.454 |
| w13 | 58 | -0.012605 | 20.15 |
| w14 | 96 | 0.016854 | 6.573 |
| w15 | 58 | 0.022009 | 65.131 |
| w16 | 53 | 0.030006 | 20.903 |
| w17 | 56 | 0.02378 | 13.73 |
| w18 | 37 | -0.008456 | -5.294 |
| w19 | 35 | -0.006703 | -9.622 |
| w20 | 26 | -0.010238 | -21.02 |
| w21 | 23 | 0.02671 | -1.271 |
| w22 | 59 | 0.009758 | 5.115 |
| w23 | 28 | 0.016854 | 26.47 |
| w24 | 64 | 0.028301 | 4.367 |
| w25 | 32 | 0.015196 | 13.794 |
| w26 | 23 | -0.025318 | 0.528 |
| w27 | 62 | 0.034357 | 264.908 |
| w28 | 18 | 0.038059 | 1.911 |
| w29 | 63 | 0.037587 | 5.32 |
| w30 | 11 | 0.000518 | -10.925 |
| w31 | 51 | 0.002342 | -19.762 |
| w32 | 49 | 0.013836 | -36.877 |

