# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 40 | 0.009689 | 9.369 |
| w23 | 42 | 0.027763 | -11.954 |
| w24 | 47 | 0.014616 | 24.511 |
| w25 | 38 | 0.022452 | 41.631 |
| w26 | 28 | -0.009542 | 4.729 |
| w27 | 43 | 0.032428 | 11.246 |
| w28 | 49 | 0.020865 | 4.132 |
| w29 | 41 | 0.0042 | -8.518 |
| w30 | 45 | -0.004889 | 1.991 |
| w31 | 47 | -0.012452 | -3.241 |
| w32 | 35 | 0.005827 | 3.436 |

