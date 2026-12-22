# Backtest of 025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.d2_sharp-rises-follow-monthly-trend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: DOT as DOTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- DOTUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 2 | 0.092163 | 20.141 |
| w17 | 12 | 0.013961 | 4.836 |
| w18 | 4 | 0.046233 | 1.75 |
| w19 | 2 | -0.038592 | -2.131 |
| w20 | 6 | 0.149725 | 26.685 |
| w21 | 4 | -0.012341 | -9.738 |
| w22 | 7 | -0.023594 | -1.157 |
| w23 | 2 | -0.063701 | -7.951 |
| w24 | 9 | -0.138022 | 1.955 |
| w25 | 4 | 0.152265 | 28.214 |
| w26 | 7 | 0.096661 | -0.016 |
| w27 | 5 | 0.150863 | 6.475 |
| w28 | 3 | 0.300261 | 4.618 |
| w29 | 7 | 0.046502 | 9.409 |
| w30 | 5 | -0.066681 | 7.802 |
| w31 | 7 | -0.022619 | -1.132 |
| w32 | 6 | -0.120828 | -6.197 |

