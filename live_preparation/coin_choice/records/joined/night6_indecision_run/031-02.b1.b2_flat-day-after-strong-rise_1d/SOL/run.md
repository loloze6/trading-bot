# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | -0.005563 | -18.829 |
| w22 | 4 | 0.00097 | 37.371 |
| w23 | 3 | 0.062269 | -1.765 |
| w24 | 2 | -0.135892 | -6.651 |
| w25 | 5 | 0.152302 | 42.921 |
| w26 | 3 | -0.044272 | -5.147 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | 0.020725 | 0.0 |
| w29 | 2 | 0.123539 | 2.693 |
| w30 | 1 | -0.063753 | -2.031 |
| w31 | 2 | 0.120247 | -2.066 |
| w32 | 4 | 0.011446 | 18.401 |

