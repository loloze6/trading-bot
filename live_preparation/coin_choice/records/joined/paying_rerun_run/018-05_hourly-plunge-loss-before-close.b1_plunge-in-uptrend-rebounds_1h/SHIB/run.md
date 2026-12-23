# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 48 | 0.014754 | -9.988 |
| w21 | 19 | 0.005397 | -13.905 |
| w22 | 51 | 0.019484 | 39.809 |
| w23 | 32 | -0.000298 | -5.415 |
| w24 | 46 | 0.071772 | 52.255 |
| w25 | 49 | 0.073264 | 143.621 |
| w26 | 28 | -0.022906 | -10.416 |
| w27 | 84 | 0.026024 | 13.214 |
| w28 | 12 | 0.016618 | -18.588 |
| w29 | 50 | 0.019598 | 1.138 |
| w30 | 19 | -0.010582 | -11.667 |
| w31 | 57 | 0.010331 | -18.148 |
| w32 | 41 | -0.009058 | -27.748 |

