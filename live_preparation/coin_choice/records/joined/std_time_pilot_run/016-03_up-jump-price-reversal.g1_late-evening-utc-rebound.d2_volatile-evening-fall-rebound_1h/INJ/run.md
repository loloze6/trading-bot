# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 20 | 0.015909 | 13.385 |
| w20 | 45 | -0.006665 | 2.822 |
| w21 | 14 | -0.116354 | -13.61 |
| w22 | 37 | 0.017042 | -10.315 |
| w23 | 40 | -0.014929 | 3.689 |
| w24 | 40 | 0.001742 | 22.792 |
| w25 | 50 | -0.056521 | -3.91 |
| w26 | 37 | -0.009945 | 2.553 |
| w27 | 54 | 0.011324 | 7.16 |
| w28 | 46 | 0.022681 | 7.822 |
| w29 | 61 | 0.001283 | 2.886 |
| w30 | 41 | -0.045667 | -27.147 |
| w31 | 61 | -0.014522 | 2.088 |
| w32 | 35 | 0.002111 | 4.435 |

