# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AAVE as AAVEUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AAVEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 6 | -0.105747 | -16.939 |
| w18 | 2 | -0.204373 | -0.245 |
| w19 | 6 | -0.031157 | 3.733 |
| w20 | 4 | 0.218429 | 20.962 |
| w21 | 3 | -0.01815 | -32.672 |
| w22 | 6 | -0.108675 | -3.819 |
| w23 | 2 | -0.001813 | 4.672 |
| w24 | 17 | -0.065474 | -9.712 |
| w25 | 7 | 0.025657 | 21.899 |
| w26 | 5 | -0.093799 | -10.263 |
| w27 | 11 | -0.102555 | 27.866 |
| w28 | 3 | 0.323418 | 7.977 |
| w29 | 10 | 0.110607 | 2.395 |
| w30 | 2 | -0.097187 | 0.275 |
| w31 | 8 | 0.008133 | 6.706 |
| w32 | 9 | 0.002132 | -2.754 |

