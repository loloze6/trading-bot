# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 3 | -0.004327 | -2.118 |
| w7 | 7 | -0.04026 | -3.826 |
| w8 | 10 | 0.023006 | 5.519 |
| w9 | 11 | 0.028955 | -0.838 |
| w10 | 8 | 0.089987 | 3.401 |
| w11 | 8 | -0.034511 | -3.31 |
| w12 | 6 | 0.102835 | 6.83 |
| w13 | 6 | 0.145288 | 6.461 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.005493 | -1.026 |
| w16 | 1 | -0.029333 | -0.233 |
| w17 | 10 | 0.059488 | 2.517 |
| w18 | 5 | -0.008551 | -0.054 |
| w19 | 6 | 0.068147 | 5.104 |
| w20 | 8 | 0.141047 | 15.029 |
| w21 | 6 | 0.039466 | 1.495 |
| w22 | 1 | 0.040744 | 0.371 |
| w23 | 1 | -0.016459 | -1.23 |
| w24 | 6 | -0.025735 | -1.984 |
| w25 | 7 | 0.073994 | 6.593 |
| w26 | 6 | 0.158174 | 11.924 |
| w27 | 1 | 0.11259 | 3.088 |
| w28 | 3 | 0.077667 | 2.418 |
| w29 | 1 | 0.010656 | 0.019 |
| w30 | 16 | -0.128775 | -10.954 |
| w31 | 12 | 0.007059 | 1.371 |
| w32 | 7 | 0.009832 | -0.517 |

