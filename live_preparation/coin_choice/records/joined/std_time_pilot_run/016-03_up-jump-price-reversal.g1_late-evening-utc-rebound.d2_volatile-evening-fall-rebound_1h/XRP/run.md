# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 36 | -0.010193 | 7.776 |
| w7 | 30 | 0.008735 | 6.479 |
| w8 | 38 | -0.028502 | -0.001 |
| w9 | 47 | 0.022353 | 4.146 |
| w10 | 46 | 0.016754 | 25.221 |
| w11 | 52 | -0.008293 | -2.615 |
| w12 | 43 | -0.01832 | 10.937 |
| w13 | 52 | -0.004119 | -6.81 |
| w14 | 35 | 0.02128 | 4.356 |
| w15 | 33 | -0.014876 | 2.167 |
| w16 | 39 | 0.02333 | 1.994 |
| w17 | 35 | -0.024567 | 2.704 |
| w18 | 38 | 0.009853 | -0.906 |
| w19 | 39 | 0.01562 | 6.013 |
| w20 | 55 | -0.032206 | 5.008 |
| w21 | 36 | 0.005079 | 2.387 |
| w22 | 42 | -0.002738 | 70.529 |
| w23 | 38 | -0.014451 | 10.128 |
| w24 | 51 | 0.044593 | -3.87 |
| w25 | 54 | -0.034238 | 37.22 |
| w26 | 39 | 0.010311 | 47.203 |
| w27 | 42 | 0.030614 | 10.936 |
| w28 | 37 | 0.056789 | 5.947 |
| w29 | 37 | -0.00035 | 24.635 |
| w30 | 47 | -0.076471 | -15.731 |
| w31 | 42 | 9.1e-05 | 6.762 |
| w32 | 51 | 0.025861 | -8.813 |

