# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 5 | -0.008378 | -0.255 |
| w20 | 5 | -0.071181 | -0.231 |
| w21 | 6 | 0.090568 | 13.593 |
| w22 | 17 | 0.121435 | 30.201 |
| w23 | 7 | 0.203244 | 16.51 |
| w24 | 23 | 0.158581 | 61.053 |
| w25 | 12 | 0.035369 | 1.916 |
| w26 | 10 | 0.121936 | 12.592 |
| w27 | 16 | 0.004377 | 4.667 |
| w28 | 8 | -0.035905 | -5.783 |
| w29 | 15 | -0.069114 | -4.868 |
| w30 | 7 | -0.207878 | -15.946 |
| w31 | 14 | -0.003757 | -5.065 |
| w32 | 11 | 0.018217 | -2.515 |

