# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 40 | -0.085551 | -19.215 |
| w18 | 39 | -0.066596 | -6.287 |
| w19 | 37 | -0.065357 | -21.338 |
| w20 | 48 | -0.036546 | -0.195 |
| w21 | 44 | -0.173508 | -39.096 |
| w22 | 29 | -0.00324 | -15.341 |
| w23 | 44 | -0.052716 | -12.926 |
| w24 | 40 | -0.084225 | -7.439 |
| w25 | 39 | 0.061453 | 15.896 |
| w26 | 53 | -0.122829 | -31.423 |
| w27 | 36 | -0.001186 | 48.387 |
| w28 | 38 | -0.150137 | 4.832 |
| w29 | 37 | -0.087614 | 10.239 |
| w30 | 58 | -0.131214 | -6.3 |
| w31 | 49 | -0.209149 | -3.395 |
| w32 | 39 | 0.036695 | -3.42 |

