# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 3 | 0.150448 | 10.662 |
| w13 | 4 | 0.199834 | 15.593 |
| w14 | 6 | 0.287555 | 32.508 |
| w15 | 4 | 0.24808 | 20.75 |
| w16 | 2 | 0.113532 | 9.058 |
| w17 | 4 | -0.027115 | -1.067 |
| w18 | 3 | -0.058938 | -4.449 |
| w19 | 7 | 0.105754 | 6.703 |
| w20 | 4 | 0.039524 | 2.495 |
| w21 | 4 | 0.268594 | 19.467 |
| w22 | 6 | 0.020614 | 1.582 |
| w23 | 3 | 0.017132 | -2.356 |
| w24 | 4 | -0.04434 | -4.786 |
| w25 | 3 | 0.11255 | 4.228 |
| w26 | 2 | -0.084591 | -7.899 |
| w27 | 3 | 0.055993 | 3.189 |
| w28 | 7 | -0.000963 | -1.829 |
| w29 | 5 | 0.014422 | 0.057 |
| w30 | 3 | 0.087352 | 3.17 |
| w31 | 4 | 0.2016 | 12.285 |
| w32 | 2 | 0.017135 | -0.314 |

