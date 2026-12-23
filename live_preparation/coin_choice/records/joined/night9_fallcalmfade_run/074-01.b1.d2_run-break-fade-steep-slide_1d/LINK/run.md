# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.021216 | -0.601 |
| w14 | 0 | None | 0.0 |
| w15 | 4 | -0.073518 | -1.499 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.123628 | 5.166 |
| w18 | 5 | -0.079633 | -6.504 |
| w19 | 13 | -0.021217 | -0.648 |
| w20 | 8 | 0.1508 | 18.658 |
| w21 | 10 | -0.074767 | -5.165 |
| w22 | 0 | None | 0.0 |
| w23 | 4 | -0.029193 | -3.183 |
| w24 | 3 | -0.016132 | -3.205 |
| w25 | 4 | 0.112221 | 6.78 |
| w26 | 9 | 0.055656 | 2.732 |
| w27 | 3 | -0.018187 | -1.529 |
| w28 | 9 | 0.060401 | 4.939 |
| w29 | 4 | -0.069835 | -3.698 |
| w30 | 15 | -0.055388 | -2.526 |
| w31 | 12 | -0.02292 | -1.243 |
| w32 | 7 | -0.158783 | -11.768 |

