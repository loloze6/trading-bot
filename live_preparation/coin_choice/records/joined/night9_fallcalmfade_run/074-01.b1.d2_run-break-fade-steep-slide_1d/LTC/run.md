# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.012893 | 0.063 |
| w2 | 6 | -0.053608 | -2.878 |
| w3 | 0 | None | 0.0 |
| w4 | 2 | -0.025893 | -2.785 |
| w5 | 0 | None | 0.0 |
| w6 | 3 | -0.062518 | -2.474 |
| w7 | 8 | -0.054832 | -3.556 |
| w8 | 15 | 0.129077 | 15.325 |
| w9 | 14 | 0.236409 | 33.574 |
| w10 | 1 | 0.122608 | 1.334 |
| w11 | 7 | -0.028747 | -2.661 |
| w12 | 14 | -0.042082 | -3.559 |
| w13 | 6 | 0.134585 | 5.466 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | 0.007033 | -0.694 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | -0.016607 | -0.973 |
| w18 | 2 | -0.022153 | -0.708 |
| w19 | 13 | 0.051791 | 3.257 |
| w20 | 8 | 0.026071 | 4.753 |
| w21 | 3 | 0.028813 | 0.296 |
| w22 | 0 | None | 0.0 |
| w23 | 2 | -0.060156 | -3.21 |
| w24 | 7 | -0.025466 | -2.681 |
| w25 | 0 | None | 0.0 |
| w26 | 8 | 0.11355 | 10.146 |
| w27 | 1 | -0.025853 | -0.931 |
| w28 | 6 | 0.027807 | 1.581 |
| w29 | 3 | 0.039153 | 0.153 |
| w30 | 14 | -0.032204 | -2.112 |
| w31 | 16 | -0.004838 | 0.558 |
| w32 | 8 | -0.021706 | -2.308 |

