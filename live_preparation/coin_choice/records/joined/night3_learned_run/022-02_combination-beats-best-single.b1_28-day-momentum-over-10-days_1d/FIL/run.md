# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 28 | 0.004 | 2.619 |
| w18 | 37 | -0.038886 | 23.897 |
| w19 | 39 | -0.015888 | 0.541 |
| w20 | 31 | 0.069574 | 8.499 |
| w21 | 39 | -0.221529 | -3.3 |
| w22 | 36 | -0.0149 | 6.057 |
| w23 | 47 | -0.072653 | -2.087 |
| w24 | 48 | 0.01046 | 17.42 |
| w25 | 34 | 0.059968 | -0.172 |
| w26 | 32 | -0.148696 | -10.261 |
| w27 | 36 | -0.015816 | 32.446 |
| w28 | 46 | -0.192355 | -4.759 |
| w29 | 46 | -0.084112 | -15.608 |
| w30 | 36 | -0.170151 | -35.397 |
| w31 | 35 | -0.088972 | -21.624 |
| w32 | 45 | -0.058415 | -30.932 |

