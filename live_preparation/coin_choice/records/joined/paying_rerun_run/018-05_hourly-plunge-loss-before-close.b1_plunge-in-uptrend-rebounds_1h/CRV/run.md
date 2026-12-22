# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 57 | -0.023614 | 6.837 |
| w17 | 52 | 0.032407 | 9.851 |
| w18 | 74 | -0.005645 | -2.244 |
| w19 | 32 | 0.013227 | -28.788 |
| w20 | 25 | -0.002084 | 13.988 |
| w21 | 17 | 0.03741 | -27.417 |
| w22 | 63 | -0.000479 | 25.959 |
| w23 | 23 | 0.011158 | -5.303 |
| w24 | 78 | 0.04402 | 20.382 |
| w25 | 37 | 0.046673 | 25.271 |
| w26 | 29 | -0.001315 | -13.454 |
| w27 | 58 | 0.014886 | 123.884 |
| w28 | 35 | 0.022932 | 1.694 |
| w29 | 60 | 0.00991 | 7.748 |
| w30 | 2 | -0.00779 | -0.71 |
| w31 | 31 | 0.013624 | -7.949 |
| w32 | 58 | 0.000117 | 13.368 |

