# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 19 | -0.001394 | 26.776 |
| w17 | 7 | 0.087618 | 3.242 |
| w18 | 11 | 0.013759 | 0.097 |
| w19 | 3 | -0.013154 | 0.557 |
| w20 | 2 | 0.051298 | 0.448 |
| w21 | 0 | None | 0.0 |
| w22 | 9 | 0.058466 | 1.937 |
| w23 | 4 | -0.000452 | -3.731 |
| w24 | 11 | -0.070876 | 17.594 |
| w25 | 7 | -0.049879 | -15.87 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.220009 | 73.66 |
| w28 | 0 | 0.176104 | 0.0 |
| w29 | 5 | -0.081433 | -2.481 |
| w30 | 5 | -0.256729 | -16.034 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.110507 | -5.878 |

