# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 33 | -0.231365 | -9.98 |
| w22 | 33 | 0.050648 | 28.125 |
| w23 | 47 | -0.113699 | -40.3 |
| w24 | 41 | -0.016703 | 9.118 |
| w25 | 48 | -0.041006 | -8.982 |
| w26 | 45 | -0.04657 | -0.234 |
| w27 | 25 | -0.092375 | 8.454 |
| w28 | 33 | -0.015972 | -1.158 |
| w29 | 47 | -0.065698 | -13.906 |
| w30 | 47 | -0.108462 | 4.196 |
| w31 | 34 | 0.045123 | 11.678 |
| w32 | 38 | 0.015602 | -13.484 |

