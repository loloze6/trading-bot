# Backtest of 018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_1h_run/plans/018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 55 | -0.02132 | 8.592 |
| w16 | 65 | 0.002144 | 53.26 |
| w17 | 40 | 0.040486 | 30.307 |
| w18 | 66 | -0.010723 | 11.347 |
| w19 | 30 | 0.02492 | -13.326 |
| w20 | 62 | 0.073918 | -13.106 |
| w21 | 44 | -0.001303 | -15.207 |
| w22 | 71 | 0.010618 | 19.771 |
| w23 | 56 | -0.017576 | -19.08 |
| w24 | 68 | -0.006818 | 40.332 |
| w25 | 50 | 0.014332 | -13.657 |
| w26 | 71 | -0.032782 | 0.937 |
| w27 | 92 | -0.001612 | 72.052 |
| w28 | 49 | 0.018703 | 11.58 |
| w29 | 80 | 0.006644 | 24.747 |
| w30 | 30 | 0.001474 | -15.943 |
| w31 | 85 | -0.017714 | 21.771 |
| w32 | 60 | -0.07781 | -19.584 |

