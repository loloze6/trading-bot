# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 1 | 0.093859 | 0.845 |
| w11 | 8 | -0.02237 | -1.697 |
| w12 | 8 | -0.010862 | -0.712 |
| w13 | 6 | 0.116316 | 4.405 |
| w14 | 0 | None | 0.0 |
| w15 | 5 | 0.140561 | 6.394 |
| w16 | 0 | None | 0.0 |
| w17 | 3 | 0.053026 | 1.463 |
| w18 | 10 | 0.147466 | 21.826 |
| w19 | 13 | 0.004808 | -0.026 |
| w20 | 9 | 0.043817 | 4.934 |
| w21 | 17 | -0.080918 | -6.036 |
| w22 | 0 | None | 0.0 |
| w23 | 7 | -0.021748 | -1.884 |
| w24 | 6 | 0.029546 | -2.93 |
| w25 | 3 | 0.01389 | 0.561 |
| w26 | 18 | 0.086912 | 8.642 |
| w27 | 1 | -0.036824 | -2.121 |
| w28 | 11 | -0.104321 | -17.377 |
| w29 | 5 | -0.036003 | -3.104 |
| w30 | 13 | -0.099174 | -6.914 |
| w31 | 13 | -0.073836 | -6.057 |
| w32 | 8 | -0.005391 | -1.617 |

