# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SOL as SOLUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 39 | 0.048373 | 0.595 |
| w20 | 48 | -0.011734 | 1.759 |
| w21 | 38 | -0.061804 | -43.81 |
| w22 | 31 | 0.001437 | 0.325 |
| w23 | 51 | 0.014608 | 1.882 |
| w24 | 56 | 0.010114 | 5.708 |
| w25 | 27 | 0.020747 | 15.785 |
| w26 | 42 | 0.037512 | 5.803 |
| w27 | 46 | 0.012588 | -2.136 |
| w28 | 41 | 0.056769 | 25.732 |
| w29 | 58 | 0.001489 | 9.879 |
| w30 | 49 | -0.038705 | 5.574 |
| w31 | 30 | -0.024022 | -11.551 |
| w32 | 60 | 0.034929 | -23.405 |

