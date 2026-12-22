# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 42 | 0.028284 | 42.087 |
| w11 | 31 | 0.021703 | 15.201 |
| w12 | 49 | -0.100955 | -2.525 |
| w13 | 31 | 0.051345 | 54.839 |
| w14 | 42 | -0.12527 | 14.117 |
| w15 | 45 | 0.009036 | -33.098 |
| w16 | 33 | 0.088592 | 98.03 |
| w17 | 31 | 0.025728 | 37.753 |
| w18 | 36 | -0.075935 | 9.683 |
| w19 | 43 | -0.02651 | -11.341 |
| w20 | 37 | -0.084444 | 2.291 |
| w21 | 47 | -0.236588 | 19.62 |
| w22 | 39 | -0.074313 | -10.686 |
| w23 | 40 | -0.041843 | 0.874 |
| w24 | 40 | 0.088277 | 80.36 |
| w25 | 32 | 0.071816 | 13.386 |
| w26 | 42 | -0.165619 | -34.164 |
| w27 | 33 | 0.168557 | 146.757 |
| w28 | 36 | -0.251276 | -35.987 |
| w29 | 39 | -0.032925 | -12.96 |
| w30 | 31 | 0.031895 | 46.164 |
| w31 | 33 | -0.116762 | -21.512 |
| w32 | 43 | 0.04789 | 14.314 |

