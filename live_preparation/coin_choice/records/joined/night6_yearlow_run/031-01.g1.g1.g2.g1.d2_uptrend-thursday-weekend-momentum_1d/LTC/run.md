# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | 0.003823 | -6.326 |
| w2 | 11 | 0.184994 | 20.361 |
| w3 | 11 | -0.042726 | -0.936 |
| w4 | 9 | -0.165165 | -15.239 |
| w5 | 13 | -0.078684 | -2.293 |
| w6 | 17 | 0.03589 | 46.1 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 16 | 0.066324 | 18.145 |
| w11 | 13 | 0.108248 | 9.61 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | 0.014132 | 2.038 |
| w14 | 8 | -0.06449 | 10.285 |
| w15 | 15 | 0.180173 | 26.486 |
| w16 | 17 | 0.101265 | 24.131 |
| w17 | 5 | 0.02818 | -2.428 |
| w18 | 8 | -0.052433 | 0.525 |
| w19 | 3 | -0.009015 | -0.305 |
| w20 | 0 | -0.165928 | 0.0 |
| w21 | 8 | 0.043086 | 13.665 |
| w22 | 15 | 0.072209 | 3.086 |
| w23 | 7 | -0.071834 | -2.95 |
| w24 | 11 | -0.08796 | -1.094 |
| w25 | 5 | -0.014159 | 15.811 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.069067 | 33.848 |
| w28 | 8 | 0.072171 | -1.495 |
| w29 | 14 | 0.005502 | 17.678 |
| w30 | 3 | -0.491856 | -32.767 |
| w31 | 4 | 0.020991 | -2.649 |
| w32 | 5 | 0.167143 | 2.737 |

