# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 45 | 0.017191 | 26.081 |
| w18 | 41 | 0.010272 | -19.752 |
| w19 | 47 | 0.02792 | -13.745 |
| w20 | 61 | -0.039084 | -8.906 |
| w21 | 37 | 0.015742 | -6.364 |
| w22 | 47 | 0.009823 | 12.171 |
| w23 | 38 | -0.00232 | -11.722 |
| w24 | 50 | -0.000767 | 10.867 |
| w25 | 52 | -0.00324 | 8.912 |
| w26 | 44 | 0.002427 | 16.511 |
| w27 | 53 | -0.001022 | 21.394 |
| w28 | 47 | 0.011332 | 6.25 |
| w29 | 58 | -0.021807 | 0.516 |
| w30 | 37 | -0.026241 | -15.491 |
| w31 | 48 | -0.017852 | -5.121 |
| w32 | 54 | -0.013263 | -3.537 |

