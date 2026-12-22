# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 6 | 0.052087 | 11.689 |
| w2 | 4 | -0.002958 | -2.792 |
| w3 | 3 | 0.244583 | 16.912 |
| w4 | 2 | 0.280192 | 23.041 |
| w5 | 2 | 0.075303 | 4.207 |
| w6 | 4 | 0.15754 | 14.578 |
| w7 | 3 | 0.089701 | 6.381 |
| w8 | 6 | -0.005582 | -6.434 |
| w9 | 4 | 0.129072 | 7.159 |
| w10 | 2 | 0.053256 | 2.61 |
| w11 | 5 | 0.050147 | 4.742 |
| w12 | 4 | -0.135084 | -17.228 |
| w13 | 7 | 0.126295 | 12.571 |
| w14 | 2 | 0.033692 | 2.155 |
| w15 | 2 | 0.059974 | 4.872 |
| w16 | 3 | 0.141058 | 12.349 |
| w17 | 2 | -0.046534 | -3.257 |
| w18 | 6 | 0.095113 | 8.127 |
| w19 | 6 | -0.032978 | -4.234 |
| w20 | 6 | -0.026725 | -5.827 |
| w21 | 6 | 0.279895 | 24.343 |
| w22 | 6 | 0.034548 | 6.291 |
| w23 | 3 | 0.072971 | 3.542 |
| w24 | 2 | 0.053972 | 4.902 |
| w25 | 3 | 0.272137 | 20.502 |
| w26 | 4 | -0.15746 | -18.849 |
| w27 | 4 | -0.067851 | -4.537 |
| w28 | 7 | 0.132416 | 9.731 |
| w29 | 4 | -0.02587 | -0.412 |
| w30 | 5 | -0.073416 | -8.902 |
| w31 | 3 | 0.26092 | 21.105 |
| w32 | 3 | -0.047686 | -4.269 |

