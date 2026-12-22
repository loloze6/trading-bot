# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 21 | 0.01489 | -1.06 |
| w21 | 22 | 0.051446 | -4.083 |
| w22 | 19 | -0.016738 | 0.877 |
| w23 | 27 | -0.025245 | -3.118 |
| w24 | 23 | 0.138451 | 51.62 |
| w25 | 27 | -0.017796 | -4.433 |
| w26 | 21 | 0.097179 | 17.394 |
| w27 | 26 | -0.022592 | -2.96 |
| w28 | 23 | 0.039661 | 9.895 |
| w29 | 25 | 0.048547 | 9.135 |
| w30 | 19 | -0.063023 | -8.601 |
| w31 | 17 | 0.002361 | 0.711 |
| w32 | 25 | -0.170029 | -24.09 |

