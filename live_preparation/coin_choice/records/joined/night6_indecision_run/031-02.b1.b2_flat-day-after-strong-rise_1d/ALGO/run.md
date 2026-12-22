# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 3 | -0.078498 | 16.983 |
| w15 | 2 | -0.071865 | -1.888 |
| w16 | 7 | 0.181302 | 19.003 |
| w17 | 2 | -0.000313 | -3.92 |
| w18 | 5 | 0.126166 | -10.848 |
| w19 | 4 | 0.089192 | 0.765 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.039429 | -17.19 |
| w22 | 2 | 0.088522 | 9.21 |
| w23 | 0 | 0.135592 | 0.0 |
| w24 | 5 | -0.069697 | 49.184 |
| w25 | 4 | -0.036339 | 39.887 |
| w26 | 2 | -0.039945 | -0.107 |
| w27 | 4 | 0.166653 | 65.67 |
| w28 | 0 | 0.093441 | 0.0 |
| w29 | 4 | 0.376174 | 23.281 |
| w30 | 3 | 0.111564 | -5.516 |
| w31 | 1 | -0.038268 | -6.197 |
| w32 | 5 | 0.170092 | -18.729 |

