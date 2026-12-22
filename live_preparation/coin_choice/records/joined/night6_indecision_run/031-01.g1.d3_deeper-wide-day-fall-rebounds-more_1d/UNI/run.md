# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 3 | 0.030479 | 1.5 |
| w18 | 5 | 0.009255 | -5.142 |
| w19 | 4 | 0.085392 | 3.7 |
| w20 | 2 | -0.000106 | 0.028 |
| w21 | 7 | 0.168577 | 13.107 |
| w22 | 6 | 0.051234 | 4.87 |
| w23 | 4 | -0.044022 | -3.604 |
| w24 | 2 | -0.039435 | -2.228 |
| w25 | 4 | -0.040937 | -1.314 |
| w26 | 5 | 0.002029 | -3.707 |
| w27 | 3 | -0.097137 | -4.896 |
| w28 | 8 | 0.132331 | 8.573 |
| w29 | 4 | -0.037163 | -1.833 |
| w30 | 4 | -0.020352 | -0.965 |
| w31 | 4 | 0.088722 | 4.505 |
| w32 | 3 | 0.107427 | 6.495 |

