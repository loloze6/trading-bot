# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 41 | -0.068828 | -30.707 |
| w13 | 25 | 0.008015 | -13.426 |
| w14 | 31 | 0.200883 | 71.467 |
| w15 | 29 | 0.018573 | 25.166 |
| w16 | 29 | -0.047786 | 51.514 |
| w17 | 30 | 0.055078 | -20.622 |
| w18 | 25 | -0.047444 | -7.048 |
| w19 | 34 | -0.113119 | 7.722 |
| w20 | 32 | 0.133032 | 24.559 |
| w21 | 35 | 0.08209 | -35.712 |
| w22 | 34 | -0.134633 | -42.253 |
| w23 | 17 | 0.075253 | 59.222 |
| w24 | 34 | -0.11762 | -33.584 |
| w25 | 26 | -0.002134 | 22.394 |
| w26 | 30 | -0.008725 | 41.846 |
| w27 | 41 | 0.01804 | -2.056 |
| w28 | 29 | -0.002712 | -17.648 |
| w29 | 33 | 0.056684 | 8.582 |
| w30 | 25 | -0.073461 | -10.593 |
| w31 | 34 | -0.032941 | -12.841 |
| w32 | 28 | -0.091505 | -25.634 |

