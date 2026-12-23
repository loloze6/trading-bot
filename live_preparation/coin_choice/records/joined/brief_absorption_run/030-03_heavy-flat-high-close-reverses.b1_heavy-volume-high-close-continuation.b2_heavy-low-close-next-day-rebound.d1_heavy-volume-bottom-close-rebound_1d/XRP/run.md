# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 6 | -0.071544 | -3.44 |
| w7 | 6 | 0.022838 | 0.666 |
| w8 | 4 | 0.113123 | 3.193 |
| w9 | 10 | 0.126249 | 9.964 |
| w10 | 7 | 0.141341 | 4.749 |
| w11 | 7 | 0.069757 | 3.316 |
| w12 | 3 | -0.000335 | -2.574 |
| w13 | 4 | 0.252887 | 8.398 |
| w14 | 7 | 0.04079 | 1.423 |
| w15 | 14 | 0.074238 | 9.702 |
| w16 | 4 | -0.042501 | -0.285 |
| w17 | 6 | 0.117219 | 8.757 |
| w18 | 4 | 0.090915 | 2.918 |
| w19 | 6 | -0.011386 | -3.084 |
| w20 | 7 | 0.047154 | 1.189 |
| w21 | 13 | 0.19866 | 18.797 |
| w22 | 8 | -0.003905 | -0.773 |
| w23 | 13 | -0.098904 | -7.976 |
| w24 | 8 | -0.186969 | -7.124 |
| w25 | 7 | 0.031365 | 3.513 |
| w26 | 3 | -0.012641 | -0.723 |
| w27 | 8 | -0.015492 | 5.31 |
| w28 | 2 | 0.053541 | 1.656 |
| w29 | 4 | 0.01056 | 0.294 |
| w30 | 0 | -0.015344 | 0.0 |
| w31 | 5 | 0.179978 | 2.496 |
| w32 | 7 | -0.009166 | -1.831 |

