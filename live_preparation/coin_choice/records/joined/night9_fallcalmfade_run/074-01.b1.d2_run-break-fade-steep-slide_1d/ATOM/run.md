# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 6 | -0.008299 | -3.649 |
| w13 | 8 | 0.017597 | 1.913 |
| w14 | 2 | -0.075031 | -5.832 |
| w15 | 5 | -0.026735 | -2.135 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.050878 | -5.099 |
| w18 | 7 | -0.003322 | -4.239 |
| w19 | 4 | 0.04043 | 2.893 |
| w20 | 9 | 0.160343 | 17.602 |
| w21 | 6 | -0.042559 | -2.943 |
| w22 | 3 | 0.076883 | 1.524 |
| w23 | 11 | -0.077981 | -6.591 |
| w24 | 8 | -0.028718 | -10.63 |
| w25 | 5 | 0.00566 | -1.698 |
| w26 | 16 | -0.045926 | -4.458 |
| w27 | 5 | -0.066154 | -7.448 |
| w28 | 11 | -0.013226 | -2.065 |
| w29 | 2 | -0.01961 | -1.191 |
| w30 | 14 | -0.086377 | -6.903 |
| w31 | 8 | -0.114115 | -9.447 |
| w32 | 7 | -0.021414 | -2.896 |

