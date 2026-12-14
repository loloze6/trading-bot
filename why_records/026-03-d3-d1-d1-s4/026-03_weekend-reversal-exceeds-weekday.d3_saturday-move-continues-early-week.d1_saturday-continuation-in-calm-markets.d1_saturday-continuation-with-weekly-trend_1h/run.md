# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV, AAVE, INJ, LDO, ONDO as CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 22 | -0.004782 | -8.039 |
| w20 | 9 | 0.021053 | -4.144 |
| w21 | 12 | 0.016789 | -11.733 |
| w22 | 11 | 0.009176 | 6.058 |
| w23 | 13 | 0.021116 | 5.8 |
| w24 | 13 | 0.018739 | 4.756 |
| w25 | 4 | 0.015199 | 1.586 |
| w26 | 4 | -0.003704 | -1.242 |
| w27 | 13 | 0.025287 | 9.046 |
| w28 | 4 | 0.000348 | -2.233 |
| w29 | 12 | 0.027097 | -3.192 |
| w30 | 6 | 0.015078 | -6.277 |
| w31 | 21 | -0.004193 | -1.564 |
| w32 | 10 | 0.018223 | 11.135 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 8 | -0.021956 | 3.532 |
| w21 | 10 | 0.021424 | -12.653 |
| w22 | 18 | -0.017357 | 1.587 |
| w23 | 12 | -0.00043 | -5.444 |
| w24 | 7 | -0.025511 | 4.544 |
| w25 | 8 | 0.0209 | -0.86 |
| w26 | 6 | -0.012617 | -10.774 |
| w27 | 10 | -0.022213 | -2.77 |
| w28 | 6 | 0.017124 | -0.143 |
| w29 | 25 | -0.000182 | 3.628 |
| w30 | 10 | 0.054127 | 9.693 |
| w31 | 14 | -0.041146 | -10.963 |
| w32 | 12 | -0.005553 | 0.049 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 14 | -0.022423 | -1.008 |
| w23 | 16 | -0.003929 | -2.467 |
| w24 | 19 | 0.019271 | 23.14 |
| w25 | 4 | 0.025484 | -3.881 |
| w26 | 6 | 0.039831 | 5.934 |
| w27 | 18 | -0.006383 | -2.028 |
| w28 | 17 | 0.065655 | 6.682 |
| w29 | 32 | 0.003979 | -13.289 |
| w30 | 11 | 0.028304 | -0.865 |
| w31 | 16 | -0.02094 | -6.321 |
| w32 | 9 | -0.005444 | -4.08 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 11 | 0.007002 | -1.435 |
| w25 | 2 | 0.000935 | 0.794 |
| w26 | 3 | 0.050892 | 5.334 |
| w27 | 14 | -0.000853 | -3.203 |
| w28 | 6 | 0.025577 | -3.622 |
| w29 | 18 | -0.007604 | -3.635 |
| w30 | 9 | -0.016355 | -2.316 |
| w31 | 18 | -0.032054 | -0.348 |
| w32 | 12 | -0.018813 | 17.286 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 7 | 0.030321 | 2.305 |
| w31 | 14 | -0.027647 | -8.38 |
| w32 | 9 | -0.001155 | 14.525 |

