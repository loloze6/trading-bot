# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 4 | -0.014907 | -1.977 |
| w2 | 3 | 0.007352 | 0.276 |
| w3 | 1 | -0.009396 | -0.085 |
| w4 | 5 | 0.043193 | 7.059 |
| w5 | 2 | -0.108621 | -2.513 |
| w6 | 3 | 0.094591 | 9.423 |
| w7 | 1 | 0.078008 | 4.279 |
| w8 | 4 | -0.133199 | -11.887 |
| w9 | 6 | 0.037021 | -2.356 |
| w10 | 2 | -0.030089 | -0.743 |
| w11 | 3 | 0.045028 | 2.661 |
| w12 | 2 | 0.125638 | 7.046 |
| w13 | 7 | 0.128019 | 10.291 |
| w14 | 4 | 0.118412 | 9.959 |
| w15 | 4 | 0.133568 | 12.141 |
| w16 | 3 | -0.03424 | -1.103 |
| w17 | 3 | 0.047585 | 5.262 |
| w18 | 6 | 0.111121 | 8.933 |
| w19 | 9 | -0.062996 | -10.385 |
| w20 | 11 | 0.065664 | 4.306 |
| w21 | 4 | 0.022638 | 1.698 |
| w22 | 4 | -0.042039 | -4.332 |
| w23 | 5 | -0.135802 | -12.476 |
| w24 | 3 | 0.067752 | 4.927 |
| w25 | 4 | 0.100332 | 9.291 |
| w26 | 3 | -0.272128 | -24.372 |
| w27 | 4 | -0.101007 | -6.919 |
| w28 | 7 | -0.084215 | -7.863 |
| w29 | 5 | 0.095178 | 7.854 |
| w30 | 1 | -0.050347 | -2.338 |
| w31 | 3 | 0.216654 | 9.624 |
| w32 | 5 | 0.067537 | 4.201 |

