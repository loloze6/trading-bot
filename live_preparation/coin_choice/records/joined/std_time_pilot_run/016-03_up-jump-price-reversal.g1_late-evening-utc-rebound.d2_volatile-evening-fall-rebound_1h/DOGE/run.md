# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOGE as DOGEUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's 1h history is shorter than the plan's warm-up: 2400 bars asked, 1710 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 32 | 0.033792 | 7.601 |
| w16 | 34 | -0.008834 | 26.58 |
| w17 | 42 | 0.016752 | 15.921 |
| w18 | 57 | -0.000293 | 12.906 |
| w19 | 54 | 0.027207 | -7.732 |
| w20 | 50 | -0.034947 | 19.65 |
| w21 | 35 | -0.015369 | 0.877 |
| w22 | 46 | 0.005722 | 19.681 |
| w23 | 41 | -0.008524 | 11.124 |
| w24 | 40 | 0.00605 | 12.221 |
| w25 | 40 | -0.001318 | 6.522 |
| w26 | 39 | 0.025303 | 28.396 |
| w27 | 38 | 0.028926 | 8.087 |
| w28 | 49 | 0.031188 | 3.801 |
| w29 | 49 | -0.021862 | 10.465 |
| w30 | 30 | -0.040038 | -16.03 |
| w31 | 38 | -0.008562 | -4.335 |
| w32 | 52 | 0.035494 | -2.251 |

