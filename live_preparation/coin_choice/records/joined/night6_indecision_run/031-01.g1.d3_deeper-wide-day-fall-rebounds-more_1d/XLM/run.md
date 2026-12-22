# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 2 | 0.130003 | 6.405 |
| w9 | 6 | -0.00068 | -5.35 |
| w10 | 4 | -0.041001 | -2.864 |
| w11 | 2 | -0.20125 | -3.952 |
| w12 | 4 | 0.038243 | 0.432 |
| w13 | 6 | 0.146873 | 11.014 |
| w14 | 2 | 0.090612 | 3.653 |
| w15 | 4 | 0.043815 | 7.959 |
| w16 | 3 | 0.028696 | 6.067 |
| w17 | 4 | 0.033454 | 0.224 |
| w18 | 3 | -0.035788 | -3.281 |
| w19 | 5 | 0.071741 | 3.167 |
| w20 | 9 | 0.129319 | 10.803 |
| w21 | 6 | 0.267278 | 21.933 |
| w22 | 5 | 0.042825 | 4.509 |
| w23 | 2 | 0.02277 | 3.163 |
| w24 | 2 | -0.082414 | -3.523 |
| w25 | 2 | 0.14117 | 9.433 |
| w26 | 2 | 0.10075 | 4.849 |
| w27 | 6 | 0.026528 | -0.062 |
| w28 | 5 | 0.071434 | 2.788 |
| w29 | 4 | 0.074507 | 8.074 |
| w30 | 3 | -0.006185 | -2.59 |
| w31 | 1 | 0.312831 | 12.417 |
| w32 | 5 | 0.041081 | 1.244 |

