# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 1 | -0.073239 | -1.476 |
| w8 | 2 | -0.002843 | 7.149 |
| w9 | 1 | -0.051917 | -2.938 |
| w10 | 11 | 0.060489 | 9.411 |
| w11 | 7 | -0.080309 | -1.391 |
| w12 | 2 | -0.051237 | -2.035 |
| w13 | 7 | 0.048834 | -4.153 |
| w14 | 7 | 0.010424 | 7.318 |
| w15 | 9 | 0.001919 | 3.669 |
| w16 | 12 | 0.095062 | 30.816 |
| w17 | 5 | -0.035741 | -4.04 |
| w18 | 3 | -0.064636 | -2.503 |
| w19 | 4 | -0.034744 | -3.856 |
| w20 | 0 | None | 0.0 |
| w21 | 1 | -0.035976 | -2.6 |
| w22 | 12 | 0.056602 | 6.193 |
| w23 | 7 | 0.488737 | 68.806 |
| w24 | 10 | -0.13417 | 0.767 |
| w25 | 15 | 0.000632 | 45.661 |
| w26 | 2 | 0.068839 | 0.049 |
| w27 | 15 | 0.031804 | 9.854 |
| w28 | 6 | 0.091467 | 0.084 |
| w29 | 20 | -0.082047 | -19.21 |
| w30 | 11 | -0.170386 | -16.064 |
| w31 | 4 | 0.058261 | 4.326 |
| w32 | 3 | 0.00934 | 2.797 |

