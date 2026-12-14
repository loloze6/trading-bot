# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX, NEAR, SUI, ZEC, XMR as AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 16 | 0.01423 | 0.171 |
| w24 | 12 | 0.001399 | -0.851 |
| w25 | 0 | None | 0.0 |
| w26 | 14 | 0.048011 | 10.233 |
| w27 | 14 | -0.003187 | 6.593 |
| w28 | 0 | None | 0.0 |
| w29 | 23 | -0.011485 | -11.399 |
| w30 | 10 | 0.009041 | -0.8 |
| w31 | 27 | 0.00434 | -7.517 |
| w32 | 16 | -0.014074 | -9.789 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 12 | 0.003761 | -4.817 |
| w25 | 4 | 0.042515 | 0.216 |
| w26 | 9 | 0.031373 | 10.981 |
| w27 | 10 | 0.022737 | 18.501 |
| w28 | 11 | 0.078969 | 16.972 |
| w29 | 20 | -0.007709 | -11.444 |
| w30 | 11 | -0.012193 | -2.282 |
| w31 | 20 | -0.012712 | -0.047 |
| w32 | 6 | -0.003561 | -0.463 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 2 | 0.032833 | 3.439 |
| w28 | 14 | 0.0203 | -8.692 |
| w29 | 22 | 0.035772 | -11.628 |
| w30 | 16 | 0.013623 | -7.901 |
| w31 | 20 | 0.025854 | 8.289 |
| w32 | 12 | 0.010305 | -7.256 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 395 days asked); w7 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9318 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.007422 | 0.0 |
| w9 | 0 | -0.005979 | 0.0 |
| w10 | 8 | 0.026626 | -3.044 |
| w11 | 12 | 0.016177 | 16.717 |
| w12 | 6 | -0.015768 | 2.867 |
| w13 | 4 | -0.016877 | 20.798 |
| w14 | 12 | 0.023495 | 3.958 |
| w15 | 8 | -0.007372 | 23.352 |
| w16 | 4 | 0.030934 | 0.933 |
| w17 | 9 | -0.008055 | 2.565 |
| w18 | 13 | -0.022061 | -20.124 |
| w19 | 6 | -0.013348 | 4.298 |
| w20 | 12 | 0.007947 | 9.208 |
| w21 | 16 | -0.014087 | -5.369 |
| w22 | 25 | -0.011928 | -10.237 |
| w23 | 10 | -0.003986 | -0.505 |
| w24 | 19 | 0.008721 | 0.087 |
| w25 | 4 | 0.010839 | -3.869 |
| w26 | 2 | 0.001134 | 2.974 |
| w27 | 7 | 0.003538 | 4.555 |
| w28 | 6 | 0.054261 | -1.104 |
| w29 | 23 | 0.01236 | -10.249 |
| w30 | 6 | -0.010954 | 3.069 |
| w31 | 14 | 0.011227 | 17.926 |
| w32 | 13 | -0.004754 | 0.051 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | 0.020786 | 0.0 |
| w9 | 0 | 0.000857 | 0.0 |
| w10 | 12 | -0.020679 | 15.82 |
| w11 | 12 | -0.017129 | 7.446 |
| w12 | 14 | 0.005814 | 3.827 |
| w13 | 2 | -0.012675 | 1.687 |
| w14 | 28 | 0.001446 | -3.459 |
| w15 | 8 | -0.018637 | 4.853 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | 0.023228 | 4.307 |
| w18 | 18 | 0.032741 | -23.405 |
| w19 | 13 | -0.00212 | 4.176 |
| w20 | 4 | 0.019665 | 1.352 |
| w21 | 22 | -0.0094 | -11.144 |
| w22 | 19 | 0.030704 | -4.233 |
| w23 | 12 | -0.023048 | 1.74 |
| w24 | 16 | -0.033598 | -8.365 |
| w25 | 0 | None | 0.0 |
| w26 | 2 | 0.0775 | 1.65 |
| w27 | 11 | -0.001059 | -2.149 |
| w28 | 8 | 0.037525 | 15.795 |
| w29 | 6 | 0.005152 | 1.063 |
| w30 | 8 | -0.003341 | -1.652 |
| w31 | 10 | 0.073925 | 19.166 |
| w32 | 14 | -0.000424 | 14.327 |

