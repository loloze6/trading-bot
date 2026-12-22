# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 1 | -0.120467 | -8.945 |
| w17 | 10 | 0.011154 | -1.418 |
| w18 | 4 | -0.078432 | -4.703 |
| w19 | 8 | 0.131945 | 7.278 |
| w20 | 11 | 0.000978 | 2.183 |
| w21 | 14 | -0.101649 | -10.864 |
| w22 | 1 | 0.022615 | 0.277 |
| w23 | 7 | -0.057354 | -5.344 |
| w24 | 9 | -0.028855 | -14.603 |
| w25 | 4 | 0.041008 | 1.266 |
| w26 | 16 | -0.107874 | -11.018 |
| w27 | 5 | -0.024592 | -4.161 |
| w28 | 11 | 0.106501 | 8.121 |
| w29 | 6 | -0.049313 | -4.151 |
| w30 | 13 | -0.122252 | -11.67 |
| w31 | 15 | -0.044012 | -3.974 |
| w32 | 14 | 0.166743 | 14.98 |

