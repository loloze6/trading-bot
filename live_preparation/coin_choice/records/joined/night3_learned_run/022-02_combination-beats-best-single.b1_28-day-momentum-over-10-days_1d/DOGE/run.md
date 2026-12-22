# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 25 | 0.009524 | -56.309 |
| w15 | 34 | 0.09001 | 61.498 |
| w16 | 18 | -0.014943 | 168.277 |
| w17 | 26 | 0.058698 | 5.455 |
| w18 | 39 | -0.027796 | -5.173 |
| w19 | 50 | -0.071424 | -2.909 |
| w20 | 38 | -0.015402 | 7.83 |
| w21 | 37 | 0.010625 | -58.083 |
| w22 | 50 | -0.097805 | -14.934 |
| w23 | 49 | -0.052306 | -12.372 |
| w24 | 50 | 0.063941 | 30.665 |
| w25 | 26 | 0.18197 | 71.886 |
| w26 | 44 | -0.112509 | -17.758 |
| w27 | 30 | 0.168667 | 174.923 |
| w28 | 36 | -0.066986 | 8.608 |
| w29 | 44 | -0.016099 | 6.609 |
| w30 | 44 | -0.018936 | 2.156 |
| w31 | 40 | -0.015644 | 2.19 |
| w32 | 37 | 0.052841 | -5.768 |

