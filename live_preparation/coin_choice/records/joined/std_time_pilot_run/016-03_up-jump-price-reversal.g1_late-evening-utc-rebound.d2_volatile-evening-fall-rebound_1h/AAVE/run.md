# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 40 | 0.012794 | 31.845 |
| w18 | 57 | -0.012953 | -9.753 |
| w19 | 42 | 0.054407 | 15.439 |
| w20 | 37 | -0.013322 | -0.231 |
| w21 | 30 | -0.010058 | -10.365 |
| w22 | 35 | 0.023948 | 3.18 |
| w23 | 30 | 0.027379 | 19.929 |
| w24 | 48 | 0.008693 | 7.659 |
| w25 | 42 | -0.046038 | 20.595 |
| w26 | 44 | 0.010445 | -5.105 |
| w27 | 51 | 0.00623 | 33.144 |
| w28 | 48 | 0.035301 | 18.848 |
| w29 | 44 | 0.025615 | 15.182 |
| w30 | 52 | -0.054693 | -5.388 |
| w31 | 44 | -0.007448 | -7.222 |
| w32 | 39 | 0.026813 | -10.048 |

