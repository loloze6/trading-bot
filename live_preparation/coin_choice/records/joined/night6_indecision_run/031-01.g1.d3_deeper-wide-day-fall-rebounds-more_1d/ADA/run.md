# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 5 | 0.008646 | 1.085 |
| w11 | 5 | 0.175467 | 13.747 |
| w12 | 4 | 0.184146 | 14.475 |
| w13 | 5 | 0.168774 | 12.774 |
| w14 | 4 | 0.164808 | 11.504 |
| w15 | 5 | 0.119461 | 14.143 |
| w16 | 1 | 0.035285 | 1.912 |
| w17 | 3 | 0.199587 | 21.522 |
| w18 | 3 | -0.091825 | -10.046 |
| w19 | 7 | -0.044564 | -5.549 |
| w20 | 8 | 0.025261 | -1.079 |
| w21 | 8 | 0.284346 | 26.199 |
| w22 | 4 | -0.027489 | -0.458 |
| w23 | 4 | -0.080019 | -10.366 |
| w24 | 3 | -0.029857 | -0.523 |
| w25 | 1 | 0.054566 | 1.816 |
| w26 | 2 | -0.052119 | -4.785 |
| w27 | 2 | -0.096054 | -8.264 |
| w28 | 6 | 0.050575 | 2.749 |
| w29 | 5 | 0.084329 | 6.875 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | 0.104661 | 4.771 |
| w32 | 6 | -0.206688 | -32.431 |

