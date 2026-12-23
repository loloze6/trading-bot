# Backtest of 031-01.g1.g1.g1_two-week-run-carries-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 21 | 0.090444 | 9.466 |
| w18 | 23 | -0.058299 | -9.258 |
| w19 | 24 | 0.093138 | 20.258 |
| w20 | 23 | 0.054709 | -3.274 |
| w21 | 25 | 0.016973 | -7.363 |
| w22 | 25 | 0.006409 | 4.623 |
| w23 | 24 | 0.080837 | 18.278 |
| w24 | 21 | -0.050123 | -7.43 |
| w25 | 20 | 0.072778 | 6.159 |
| w26 | 21 | 0.043011 | 8.583 |
| w27 | 27 | 0.003089 | 2.15 |
| w28 | 22 | -0.028235 | 11.1 |
| w29 | 22 | -0.086978 | -3.174 |
| w30 | 27 | -0.017641 | -11.901 |
| w31 | 21 | 0.011772 | 13.438 |
| w32 | 27 | -0.042649 | 1.397 |

