# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ALGO as ALGOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's 1h history is shorter than the plan's warm-up: 2400 bars asked, 2175 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 22 | 0.055474 | 12.632 |
| w16 | 45 | 0.02402 | -5.205 |
| w17 | 41 | -0.002267 | 25.357 |
| w18 | 47 | -0.01076 | 34.16 |
| w19 | 44 | 0.017335 | -2.698 |
| w20 | 27 | -0.01098 | 1.607 |
| w21 | 48 | -0.019667 | -9.263 |
| w22 | 48 | 0.017624 | 14.739 |
| w23 | 41 | 0.038986 | 4.968 |
| w24 | 56 | 0.032875 | 17.752 |
| w25 | 40 | -0.022654 | 23.016 |
| w26 | 41 | 0.002051 | 0.822 |
| w27 | 38 | -0.011021 | 10.561 |
| w28 | 41 | 0.015037 | 2.758 |
| w29 | 34 | -0.003756 | -0.245 |
| w30 | 40 | -0.047331 | -11.36 |
| w31 | 50 | -0.007319 | 4.272 |
| w32 | 65 | 0.014116 | -26.217 |

