# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 100 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 43 | 0.002649 | 0.704 |
| w12 | 32 | 0.044131 | 12.812 |
| w13 | 46 | -0.012452 | 10.152 |
| w14 | 34 | 0.027354 | 1.6 |
| w15 | 43 | 0.059472 | -9.273 |
| w16 | 45 | 0.025823 | 6.439 |
| w17 | 55 | -0.014588 | 49.109 |
| w18 | 61 | 0.014906 | -12.14 |
| w19 | 40 | 0.040607 | -3.204 |
| w20 | 49 | -0.000379 | 11.907 |
| w21 | 57 | -0.038666 | -7.284 |
| w22 | 36 | 0.020844 | 44.429 |
| w23 | 44 | -0.002487 | -12.339 |
| w24 | 45 | 0.046055 | 11.094 |
| w25 | 55 | -0.012686 | 10.514 |
| w26 | 30 | 0.022944 | 23.994 |
| w27 | 41 | 0.016658 | 10.261 |
| w28 | 37 | 0.044844 | 4.331 |
| w29 | 62 | -0.008012 | 17.888 |
| w30 | 51 | -0.043174 | -22.563 |
| w31 | 42 | -0.015055 | 12.753 |
| w32 | 66 | 0.006174 | -41.523 |

