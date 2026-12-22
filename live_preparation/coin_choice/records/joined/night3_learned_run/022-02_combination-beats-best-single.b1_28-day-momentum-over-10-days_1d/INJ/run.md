# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 43 | -0.034507 | 14.02 |
| w20 | 38 | 0.050076 | 12.0 |
| w21 | 33 | -0.073936 | -7.095 |
| w22 | 33 | 0.03628 | 135.646 |
| w23 | 38 | -0.111834 | -16.026 |
| w24 | 37 | 0.028498 | 152.127 |
| w25 | 33 | 0.004154 | 2.892 |
| w26 | 42 | -0.149017 | -32.907 |
| w27 | 54 | -0.047808 | -25.833 |
| w28 | 46 | -0.143601 | 5.404 |
| w29 | 48 | -0.054225 | -5.587 |
| w30 | 32 | -0.010933 | 34.401 |
| w31 | 43 | -0.027431 | -4.068 |
| w32 | 33 | 0.02327 | -1.259 |

