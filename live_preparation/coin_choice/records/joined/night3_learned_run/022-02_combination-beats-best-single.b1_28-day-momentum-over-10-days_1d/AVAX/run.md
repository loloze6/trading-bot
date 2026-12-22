# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 42 | 0.116084 | 67.012 |
| w21 | 35 | -0.231659 | -23.738 |
| w22 | 28 | -0.037406 | -22.007 |
| w23 | 41 | -0.014923 | 9.496 |
| w24 | 36 | 0.21583 | 240.812 |
| w25 | 37 | 0.021303 | -4.396 |
| w26 | 47 | -0.142409 | -27.986 |
| w27 | 36 | -0.04383 | 22.764 |
| w28 | 36 | -0.089312 | 5.258 |
| w29 | 50 | -0.086971 | -17.682 |
| w30 | 36 | 0.029051 | 12.885 |
| w31 | 39 | -0.052506 | -5.986 |
| w32 | 33 | 0.033736 | 7.301 |

