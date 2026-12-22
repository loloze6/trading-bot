# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.247467 | 0.0 |
| w2 | 24 | 0.009299 | 3.039 |
| w3 | 2 | -0.016093 | 0.314 |
| w4 | 16 | 0.092196 | 5.071 |
| w5 | 32 | 0.014592 | 1.577 |
| w6 | 73 | 0.016905 | 23.098 |
| w7 | 10 | 0.064822 | 0.515 |
| w8 | 46 | -0.008316 | 5.018 |
| w9 | 72 | -0.022776 | -25.337 |
| w10 | 28 | 0.016274 | 12.648 |
| w11 | 29 | 0.03338 | 8.734 |
| w12 | 33 | 0.011186 | 8.427 |
| w13 | 58 | -0.012793 | 23.889 |
| w14 | 31 | -0.010304 | 20.043 |
| w15 | 65 | 0.031302 | 11.415 |
| w16 | 47 | 0.022126 | 3.407 |
| w17 | 41 | 0.013092 | 24.322 |
| w18 | 47 | -0.009168 | -9.819 |
| w19 | 29 | 0.026117 | -2.887 |
| w20 | 43 | 0.001954 | 31.055 |
| w21 | 40 | -0.024677 | -1.156 |
| w22 | 52 | -0.033379 | 1.213 |
| w23 | 33 | 0.005284 | 9.304 |
| w24 | 35 | 0.015019 | 1.799 |
| w25 | 58 | -0.032061 | 13.487 |
| w26 | 29 | 0.017099 | 5.457 |
| w27 | 48 | -0.006176 | 13.116 |
| w28 | 36 | 0.015409 | 1.261 |
| w29 | 32 | 0.014163 | 2.14 |
| w30 | 28 | -0.020619 | 0.591 |
| w31 | 35 | -0.024679 | 10.668 |
| w32 | 49 | 0.003068 | -20.492 |

