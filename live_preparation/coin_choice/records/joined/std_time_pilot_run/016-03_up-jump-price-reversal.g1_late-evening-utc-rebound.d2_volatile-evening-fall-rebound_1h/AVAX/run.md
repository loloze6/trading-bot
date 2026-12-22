# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 29 | -0.030729 | -7.612 |
| w21 | 38 | -0.02285 | -13.199 |
| w22 | 36 | 0.005905 | -0.073 |
| w23 | 43 | -0.002916 | -6.008 |
| w24 | 45 | 0.002929 | 15.035 |
| w25 | 37 | 0.027666 | 17.103 |
| w26 | 46 | 0.021804 | 7.352 |
| w27 | 48 | 0.001606 | 10.94 |
| w28 | 46 | 0.023612 | 3.76 |
| w29 | 54 | -0.001505 | -7.828 |
| w30 | 47 | 0.011977 | 17.052 |
| w31 | 44 | -0.003894 | 10.356 |
| w32 | 71 | 0.044965 | -19.907 |

