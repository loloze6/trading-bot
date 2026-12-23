# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 46 | -0.02966 | 16.741 |
| w21 | 43 | -0.041177 | -12.547 |
| w22 | 49 | 0.022467 | 18.034 |
| w23 | 53 | 0.022509 | -2.391 |
| w24 | 40 | 0.030821 | 29.357 |
| w25 | 31 | 0.046679 | 30.389 |
| w26 | 31 | 0.019073 | 24.654 |
| w27 | 36 | 0.033409 | 8.097 |
| w28 | 39 | 0.029283 | 7.897 |
| w29 | 46 | 0.010072 | -2.679 |
| w30 | 43 | -0.045244 | -22.722 |
| w31 | 40 | -0.004538 | 6.681 |
| w32 | 69 | 0.018891 | -26.12 |

