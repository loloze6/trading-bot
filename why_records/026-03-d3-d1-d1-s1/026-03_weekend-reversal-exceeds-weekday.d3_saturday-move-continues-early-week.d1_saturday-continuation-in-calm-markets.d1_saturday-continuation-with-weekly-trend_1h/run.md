# Backtest of 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h

- Plan: `../../../home/user/trading-bot/strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d1_saturday-continuation-with-weekly-trend_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD; 1h bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8976 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 2 | 0.008692 | -0.431 |
| w3 | 20 | -0.032522 | 11.205 |
| w4 | 3 | 0.012556 | 2.303 |
| w5 | 0 | None | 0.0 |
| w6 | 6 | -0.004568 | -3.239 |
| w7 | 6 | 0.003483 | -1.72 |
| w8 | 17 | -0.002389 | 9.07 |
| w9 | 13 | -0.006943 | 14.409 |
| w10 | 12 | 0.025687 | 21.579 |
| w11 | 3 | -0.003166 | 17.346 |
| w12 | 9 | 0.016804 | 18.435 |
| w13 | 14 | -2.1e-05 | -6.264 |
| w14 | 10 | 0.009987 | 18.445 |
| w15 | 14 | 0.001806 | 6.981 |
| w16 | 4 | -0.017042 | 3.594 |
| w17 | 5 | 0.030305 | 11.37 |
| w18 | 13 | 0.03714 | -7.36 |
| w19 | 13 | 0.021641 | -1.742 |
| w20 | 11 | 0.004759 | 24.734 |
| w21 | 16 | -0.016001 | -12.93 |
| w22 | 14 | 0.005575 | 1.704 |
| w23 | 19 | 0.010315 | 1.358 |
| w24 | 8 | 0.026976 | 28.276 |
| w25 | 2 | 0.01976 | 3.68 |
| w26 | 0 | None | 0.0 |
| w27 | 9 | -0.019354 | 10.939 |
| w28 | 11 | -0.013063 | 2.322 |
| w29 | 21 | 0.020193 | -8.919 |
| w30 | 6 | -0.003881 | -1.303 |
| w31 | 6 | 0.034771 | -2.667 |
| w32 | 9 | -0.001872 | -3.369 |

- LTCUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 2967 before the window); w2 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 4248 before the window); w3 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 5740 before the window); w4 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 6761 before the window); w5 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8664 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 0 | 0.021104 | 0.0 |
| w7 | 0 | -0.008813 | 0.0 |
| w8 | 0 | -0.004499 | 0.0 |
| w9 | 0 | -0.025946 | 0.0 |
| w10 | 2 | -0.034119 | -0.804 |
| w11 | 6 | 0.006146 | 6.2 |
| w12 | 13 | -0.000359 | 5.709 |
| w13 | 6 | -0.006138 | 7.975 |
| w14 | 17 | -0.005164 | 22.803 |
| w15 | 8 | 0.007344 | -2.651 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.001631 | 11.293 |
| w18 | 8 | 0.029289 | -10.601 |
| w19 | 15 | 0.039912 | 7.515 |
| w20 | 10 | 0.03871 | 14.517 |
| w21 | 14 | 0.009951 | -12.582 |
| w22 | 15 | -0.028788 | 1.151 |
| w23 | 9 | -0.011901 | 2.514 |
| w24 | 20 | 0.02697 | 10.282 |
| w25 | 6 | 0.009568 | -4.519 |
| w26 | 3 | 0.003279 | 2.614 |
| w27 | 14 | 0.001056 | -9.109 |
| w28 | 2 | 0.019089 | 1.1 |
| w29 | 16 | 0.030628 | -6.64 |
| w30 | 12 | 0.008304 | -1.129 |
| w31 | 16 | 0.017828 | -1.276 |
| w32 | 18 | 0.002064 | -7.03 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | -0.002909 | 0.0 |
| w10 | 11 | -0.02747 | 4.008 |
| w11 | 12 | 0.000655 | 27.357 |
| w12 | 8 | 0.011475 | 14.449 |
| w13 | 6 | -0.000187 | -0.157 |
| w14 | 22 | -0.003838 | 9.599 |
| w15 | 8 | 0.015135 | 5.351 |
| w16 | 0 | None | 0.0 |
| w17 | 15 | 0.005821 | 8.045 |
| w18 | 13 | 0.036199 | -4.516 |
| w19 | 19 | 0.041679 | 22.138 |
| w21 | 0 | 0.012614 | 0.0 |
| w22 | 0 | -0.00218 | 0.0 |
| w23 | 0 | -0.003623 | 0.0 |
| w24 | 10 | 0.072435 | 15.219 |
| w25 | 2 | -0.00877 | -6.983 |
| w26 | 7 | 0.022205 | 18.974 |
| w27 | 12 | 0.003841 | 10.768 |
| w28 | 0 | None | 0.0 |
| w29 | 22 | -0.010449 | -1.807 |
| w30 | 14 | -0.019243 | 1.143 |
| w31 | 14 | 0.0006 | 8.193 |
| w32 | 15 | -0.020216 | -2.804 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8 (the coin's history is shorter than the plan's warm-up: 395 days asked); w9 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 9430 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 9 | 0.046165 | 2.552 |
| w11 | 10 | -0.024269 | -1.315 |
| w12 | 15 | -0.0164 | 6.674 |
| w13 | 4 | -0.002525 | 1.912 |
| w14 | 17 | 0.001896 | 23.536 |
| w15 | 8 | -0.016658 | 16.718 |
| w16 | 4 | -0.01574 | 2.39 |
| w17 | 13 | 0.005085 | 1.113 |
| w18 | 13 | 0.023266 | -6.475 |
| w19 | 17 | 0.024873 | 23.76 |
| w20 | 6 | -0.025304 | 6.2 |
| w21 | 14 | -0.010676 | -9.753 |
| w22 | 12 | 0.01708 | 4.089 |
| w23 | 10 | -0.008185 | -12.693 |
| w24 | 8 | -0.001341 | 5.329 |
| w25 | 2 | -0.001971 | 0.646 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.010401 | -4.236 |
| w28 | 5 | 0.083821 | -2.839 |
| w29 | 11 | 0.001166 | 1.018 |
| w30 | 11 | 0.002193 | -3.447 |
| w31 | 18 | 0.000314 | -10.176 |
| w32 | 11 | 0.005267 | 8.395 |

- ETHUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 395 days asked); w4 (the coin's 1h history is shorter than the plan's warm-up: 9480 bars asked, 8940 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | -0.002507 | 1.653 |
| w6 | 10 | 0.021892 | 5.601 |
| w7 | 0 | -0.010483 | 0.0 |
| w8 | 0 | -0.001678 | 0.0 |
| w9 | 0 | -0.003834 | 0.0 |
| w10 | 10 | 0.020003 | 0.052 |
| w11 | 8 | -0.005234 | 15.787 |
| w12 | 17 | 0.015998 | 19.99 |
| w13 | 6 | 0.013221 | 2.278 |
| w14 | 12 | 0.017692 | 6.85 |
| w15 | 10 | -0.029304 | 6.009 |
| w16 | 2 | -0.009766 | 2.407 |
| w17 | 10 | -0.007605 | 3.836 |
| w18 | 10 | 0.047157 | -0.312 |
| w19 | 10 | 0.043299 | 3.187 |
| w20 | 9 | 0.031412 | 17.467 |
| w21 | 15 | -0.031555 | -1.802 |
| w22 | 11 | 0.034662 | 6.62 |
| w23 | 19 | 0.008563 | 0.59 |
| w24 | 8 | 0.017766 | 12.29 |
| w25 | 4 | 0.00734 | 7.974 |
| w26 | 2 | -0.001322 | 0.541 |
| w27 | 7 | 0.003337 | 3.377 |
| w28 | 0 | None | 0.0 |
| w29 | 17 | -0.006081 | -1.029 |
| w30 | 6 | 0.01199 | -1.826 |
| w31 | 17 | -0.011847 | 0.105 |
| w32 | 16 | 0.00827 | 0.408 |

