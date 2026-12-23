# Backtest of 031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 385 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 10 | 0.16048 | 10.487 |
| w5 | 20 | -0.00501 | 3.674 |
| w6 | 8 | 0.186513 | 10.249 |
| w7 | 14 | -0.088148 | -7.441 |
| w8 | 0 | None | 0.0 |
| w9 | 16 | 0.127814 | 9.022 |
| w10 | 9 | 0.133158 | 6.742 |
| w11 | 1 | 0.121535 | 5.123 |
| w12 | 2 | -0.006392 | -0.362 |
| w13 | 19 | 0.094627 | 6.171 |
| w14 | 0 | None | 0.0 |
| w15 | 10 | 0.11501 | 12.65 |
| w16 | 11 | 0.141075 | 12.47 |
| w17 | 21 | 0.097195 | 11.258 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 23 | 0.152574 | 14.298 |
| w21 | 8 | 0.004696 | -3.545 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | 0.148837 | 8.372 |
| w25 | 28 | -0.010593 | -0.081 |
| w26 | 18 | 0.198988 | 17.767 |
| w27 | 10 | -0.002827 | 0.929 |
| w28 | 18 | 0.13901 | 8.325 |
| w29 | 12 | 0.086409 | 10.356 |
| w30 | 6 | -0.061484 | -2.464 |
| w31 | 7 | 0.21341 | 13.313 |
| w32 | 3 | 0.059982 | 1.576 |

