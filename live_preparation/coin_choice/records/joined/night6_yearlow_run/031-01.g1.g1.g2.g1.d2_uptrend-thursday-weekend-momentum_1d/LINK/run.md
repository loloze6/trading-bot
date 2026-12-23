# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 10 | 0.140138 | 12.411 |
| w14 | 13 | -0.185766 | 1.085 |
| w15 | 5 | 0.05147 | 8.164 |
| w16 | 19 | 0.08847 | 22.102 |
| w17 | 9 | 0.13183 | 4.505 |
| w18 | 9 | -0.006434 | -0.502 |
| w19 | 0 | None | 0.0 |
| w20 | 5 | 0.133269 | 3.948 |
| w21 | 7 | 0.171276 | 9.666 |
| w22 | 12 | -0.063388 | -5.524 |
| w23 | 4 | -0.095877 | -9.537 |
| w24 | 15 | 0.089195 | 18.966 |
| w25 | 7 | 0.007153 | 0.431 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.215397 | 41.295 |
| w28 | 3 | 0.003604 | -1.62 |
| w29 | 14 | -0.00937 | 7.923 |
| w30 | 1 | -0.092225 | -1.21 |
| w31 | 5 | 0.011613 | -4.57 |
| w32 | 9 | 0.103546 | 4.35 |

