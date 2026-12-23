# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 0 | None | 0.0 |
| w3 | 5 | -0.083384 | -2.01 |
| w4 | 27 | -0.022183 | -1.478 |
| w5 | 27 | -0.00259 | 5.664 |
| w6 | 16 | 0.095807 | 10.333 |
| w7 | 2 | 0.022242 | 0.252 |
| w8 | 0 | None | 0.0 |
| w9 | 1 | 0.021154 | 0.356 |
| w10 | 17 | 0.017282 | 3.809 |
| w11 | 7 | 0.200467 | 12.567 |
| w12 | 0 | None | 0.0 |
| w13 | 16 | 0.093899 | 1.637 |
| w14 | 0 | None | 0.0 |
| w15 | 22 | 0.089722 | 13.897 |
| w16 | 14 | 0.0713 | 7.127 |
| w17 | 17 | 0.177844 | 13.766 |
| w18 | 6 | 0.004208 | -0.509 |
| w19 | 0 | None | 0.0 |
| w20 | 16 | 0.125564 | 6.36 |
| w21 | 7 | 0.364522 | 22.262 |
| w22 | 5 | 0.129593 | 4.455 |
| w23 | 11 | 0.006584 | -1.008 |
| w24 | 0 | None | 0.0 |
| w25 | 20 | 0.105792 | 14.596 |
| w26 | 5 | 0.050195 | 0.572 |
| w27 | 19 | 0.001009 | 4.105 |
| w28 | 16 | -0.14424 | -14.63 |
| w29 | 0 | None | 0.0 |
| w30 | 15 | -0.109019 | -8.477 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

