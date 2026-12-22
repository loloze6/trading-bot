# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: NEAR as NEARUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 5 | 0.019726 | 1.589 |
| w23 | 5 | -0.017267 | -4.684 |
| w24 | 4 | 0.103274 | 8.791 |
| w25 | 5 | 0.029251 | 2.792 |
| w26 | 1 | -0.070829 | -1.967 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.055458 | -7.464 |
| w29 | 4 | 0.013677 | 0.433 |
| w30 | 5 | -0.08677 | -6.672 |
| w31 | 3 | 0.071621 | 4.298 |
| w32 | 4 | -0.160266 | -10.737 |

