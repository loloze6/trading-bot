# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 26 | 0.09289 | 14.847 |
| w8 | 22 | 0.016258 | -4.094 |
| w9 | 26 | 0.017494 | -24.568 |
| w10 | 26 | 0.000581 | 4.028 |
| w11 | 23 | 0.077398 | 4.681 |
| w12 | 31 | 0.09433 | 5.509 |
| w13 | 26 | 0.066461 | 15.325 |
| w14 | 23 | 0.110593 | 19.491 |
| w15 | 35 | -0.044392 | -6.703 |
| w16 | 27 | -0.023852 | 18.573 |
| w17 | 10 | 0.06615 | 0.917 |
| w18 | 28 | -0.053304 | -18.716 |
| w19 | 18 | 0.121993 | 9.909 |
| w20 | 15 | 0.053393 | -2.676 |
| w21 | 18 | -0.091998 | -21.805 |
| w22 | 27 | 0.055448 | 10.57 |
| w23 | 22 | 0.19157 | 47.902 |
| w24 | 32 | -0.108178 | -11.556 |
| w25 | 31 | 0.12437 | 52.305 |
| w26 | 32 | 0.194568 | 18.256 |
| w27 | 33 | 0.116441 | 27.491 |
| w28 | 26 | -0.011365 | -2.681 |
| w29 | 22 | -0.049464 | 0.985 |
| w30 | 36 | -0.08069 | -11.956 |
| w31 | 23 | -0.073427 | -9.645 |
| w32 | 25 | -0.130639 | -45.211 |

