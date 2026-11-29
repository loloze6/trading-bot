# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets_1d

- Plan: `../../../../../03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 19 | 0.078913 | 10.695 |
| w2 | 61 | 0.095778 | 54.623 |
| w3 | 31 | 0.112831 | 49.755 |
| w4 | 44 | -0.106464 | -22.174 |
| w5 | 62 | 0.078185 | 66.332 |
| w6 | 48 | -0.100556 | 7.917 |
| w7 | 39 | 0.060129 | 4.794 |
| w8 | 34 | 0.067023 | 5.332 |
| w9 | 37 | -0.058957 | -36.684 |
| w10 | 31 | 0.094176 | 20.254 |
| w11 | 43 | 0.01287 | 17.856 |
| w12 | 27 | 0.11915 | 11.679 |
| w13 | 44 | 0.039589 | 2.28 |
| w14 | 20 | 0.003459 | 4.796 |
| w15 | 62 | 0.021532 | 42.798 |
| w16 | 54 | -0.004244 | 14.929 |
| w17 | 46 | -0.028936 | -14.167 |
| w18 | 57 | 0.050643 | 3.777 |
| w19 | 34 | -0.038597 | -10.775 |
| w20 | 40 | 0.030852 | -13.728 |
| w21 | 37 | 0.008447 | -11.128 |
| w22 | 59 | -0.047656 | 15.063 |
| w23 | 33 | 0.087504 | 7.934 |
| w24 | 54 | 0.091987 | 48.502 |
| w25 | 50 | -0.014937 | 6.916 |
| w26 | 45 | 0.075708 | 11.753 |
| w27 | 18 | 0.162087 | 38.598 |
| w28 | 41 | 0.048564 | 4.433 |
| w29 | 19 | -0.051334 | -6.821 |
| w30 | 59 | -0.065284 | -27.072 |
| w31 | 27 | -0.104587 | -34.007 |
| w32 | 31 | -0.082458 | -14.255 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 16 | 0.006585 | -0.224 |
| w2 | 46 | -0.033823 | -10.537 |
| w3 | 42 | 0.187102 | 56.294 |
| w4 | 48 | 0.037893 | 19.665 |
| w5 | 14 | -0.080477 | 0.759 |
| w6 | 45 | 0.081979 | 56.383 |
| w7 | 14 | -0.013315 | -2.472 |
| w8 | 28 | 0.148538 | 7.905 |
| w9 | 55 | 0.054146 | -14.276 |
| w10 | 48 | 0.003807 | 12.468 |
| w11 | 34 | 0.109758 | 13.62 |
| w12 | 44 | 0.137813 | 9.439 |
| w13 | 61 | 0.133487 | 38.193 |
| w14 | 30 | 0.166795 | 37.852 |
| w15 | 67 | 0.063105 | 28.082 |
| w16 | 39 | -0.148836 | -10.129 |
| w17 | 45 | 0.039034 | 0.326 |
| w18 | 47 | -0.121503 | -26.872 |
| w19 | 38 | 0.081283 | 2.59 |
| w20 | 32 | 0.096537 | 2.593 |
| w21 | 51 | 0.050102 | -2.108 |
| w22 | 45 | 0.010168 | 4.556 |
| w23 | 29 | 0.079342 | 13.908 |
| w24 | 34 | 0.039478 | 6.504 |
| w25 | 59 | 0.111224 | 28.987 |
| w26 | 44 | 0.196222 | 15.541 |
| w27 | 60 | 0.090577 | 55.049 |
| w28 | 37 | -0.031219 | -5.544 |
| w29 | 48 | 0.051034 | 10.446 |
| w30 | 28 | 0.005643 | -4.515 |
| w31 | 32 | -0.056549 | -18.512 |
| w32 | 40 | -0.142003 | -33.545 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 200 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 27 | 0.089209 | 11.714 |
| w8 | 20 | 0.054595 | -2.986 |
| w9 | 34 | 0.170723 | 33.109 |
| w10 | 45 | -0.114549 | -18.413 |
| w11 | 20 | 0.156155 | 27.974 |
| w12 | 37 | -0.030691 | -14.758 |
| w13 | 57 | -0.035221 | -10.398 |
| w14 | 36 | 0.028733 | 14.138 |
| w15 | 51 | -0.030654 | -2.08 |
| w16 | 35 | 0.011791 | 25.19 |
| w17 | 40 | 0.156152 | 22.664 |
| w18 | 33 | 0.074581 | 5.3 |
| w19 | 36 | 0.112169 | 6.941 |
| w21 | 36 | 0.283405 | 74.799 |
| w22 | 34 | 0.023982 | 10.688 |
| w23 | 26 | -0.072195 | -11.546 |
| w24 | 32 | -0.045148 | 0.827 |
| w25 | 53 | -0.046974 | -18.883 |
| w26 | 38 | 0.136939 | 40.23 |
| w27 | 25 | 0.219935 | 145.957 |
| w28 | 15 | -0.078621 | -8.57 |
| w29 | 37 | -0.054783 | -6.112 |
| w30 | 39 | -0.053006 | -17.061 |
| w31 | 29 | 0.076383 | 2.15 |
| w32 | 39 | 0.128637 | 23.06 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 32 | 0.121172 | 4.788 |
| w9 | 65 | -0.095463 | -51.664 |
| w10 | 23 | 0.125225 | 22.329 |
| w11 | 19 | 0.113725 | 9.714 |
| w12 | 35 | 0.104398 | 7.244 |
| w13 | 41 | 0.186255 | 61.074 |
| w14 | 22 | 0.09008 | 14.539 |
| w15 | 46 | -0.034373 | -16.66 |
| w16 | 37 | -0.088202 | 1.096 |
| w17 | 32 | 0.126911 | 16.4 |
| w18 | 57 | -0.107453 | -34.308 |
| w19 | 65 | 0.017652 | -16.992 |
| w20 | 48 | 0.12167 | 2.186 |
| w21 | 24 | 0.13667 | 8.286 |
| w22 | 53 | -0.018687 | -4.273 |
| w23 | 40 | 0.164406 | 48.209 |
| w24 | 33 | 0.088878 | 15.973 |
| w25 | 42 | -0.040334 | -3.664 |
| w26 | 43 | 0.069192 | -0.567 |
| w27 | 42 | -0.02224 | 1.009 |
| w28 | 40 | 0.006284 | -3.9 |
| w29 | 37 | 0.008773 | 4.578 |
| w30 | 50 | 0.077561 | 10.593 |
| w31 | 23 | 0.039068 | -0.14 |
| w32 | 35 | -0.185836 | -54.594 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 27 | 0.06203 | 6.795 |
| w3 | 39 | -0.036824 | -24.964 |
| w4 | 50 | -0.019163 | 51.1 |
| w5 | 45 | -0.011336 | 22.415 |
| w6 | 44 | 0.012838 | 16.66 |
| w7 | 54 | 0.095732 | 13.566 |
| w8 | 33 | 0.103349 | 4.161 |
| w9 | 62 | 0.058925 | -12.111 |
| w10 | 35 | 0.017558 | 3.076 |
| w11 | 49 | 0.080495 | 17.137 |
| w12 | 40 | 0.15761 | 16.864 |
| w13 | 64 | -0.100123 | -11.676 |
| w14 | 27 | 0.060162 | 25.878 |
| w15 | 54 | -0.009737 | 0.572 |
| w16 | 36 | 0.121191 | 34.44 |
| w17 | 32 | -0.028067 | -5.833 |
| w18 | 44 | -0.024203 | -7.762 |
| w19 | 41 | 0.032308 | -2.332 |
| w20 | 55 | -0.131573 | -43.108 |
| w21 | 21 | -0.118102 | -18.842 |
| w22 | 61 | 0.005369 | 18.721 |
| w23 | 41 | 0.010901 | -3.342 |
| w24 | 64 | -0.017922 | 18.165 |
| w25 | 53 | -0.152263 | -21.396 |
| w26 | 47 | -0.050367 | -24.116 |
| w27 | 41 | 0.139039 | 35.099 |
| w28 | 48 | 0.054129 | -11.357 |
| w29 | 37 | 0.058614 | 30.563 |
| w30 | 41 | -0.095303 | -19.891 |
| w31 | 32 | -0.161594 | -36.752 |
| w32 | 27 | 0.016341 | 1.57 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 28 | 0.076546 | 4.42 |
| w12 | 36 | 0.147226 | 10.807 |
| w13 | 66 | 0.005112 | 8.305 |
| w14 | 45 | 0.11911 | 34.076 |
| w15 | 71 | 0.106857 | 31.3 |
| w16 | 46 | 0.207508 | 68.104 |
| w17 | 44 | 0.033128 | 21.943 |
| w18 | 51 | -0.138458 | -41.847 |
| w19 | 28 | -0.050299 | -10.455 |
| w20 | 40 | -0.050356 | -17.096 |
| w21 | 38 | 0.060169 | -9.187 |
| w22 | 58 | 0.071888 | 26.093 |
| w23 | 35 | -0.126061 | -30.361 |
| w24 | 56 | 0.219678 | 123.713 |
| w25 | 53 | -0.064326 | -18.395 |
| w26 | 38 | 0.243328 | 33.712 |
| w27 | 29 | 0.094396 | 44.08 |
| w28 | 13 | -0.076449 | -2.906 |
| w29 | 53 | 0.098956 | 19.166 |
| w30 | 36 | -0.035035 | -18.739 |
| w31 | 29 | 0.044102 | -0.827 |
| w32 | 39 | -0.067627 | -19.409 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 30 | -0.027513 | -18.439 |
| w14 | 39 | 0.025373 | 22.554 |
| w15 | 34 | 0.065544 | 10.948 |
| w16 | 50 | 0.085051 | 45.888 |
| w17 | 38 | 0.202182 | 45.427 |
| w18 | 53 | 0.108703 | 22.612 |
| w19 | 42 | 0.087465 | 2.274 |
| w20 | 42 | -0.086166 | -28.178 |
| w21 | 41 | -0.000553 | -7.908 |
| w22 | 43 | 0.107346 | 19.681 |
| w23 | 27 | 0.00692 | -15.381 |
| w24 | 79 | 0.161105 | 53.96 |
| w25 | 43 | -0.072574 | -20.464 |
| w26 | 35 | 0.054401 | -12.054 |
| w27 | 55 | 0.095708 | 26.889 |
| w28 | 27 | 0.003102 | -5.431 |
| w29 | 33 | 0.07634 | 6.805 |
| w30 | 33 | 0.07555 | -5.062 |
| w31 | 30 | -0.019221 | -8.58 |
| w32 | 56 | 0.095551 | 3.95 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 47 | 0.169591 | 16.033 |
| w16 | 48 | 0.075601 | 42.257 |
| w17 | 40 | 0.255883 | 51.796 |
| w18 | 48 | 0.164104 | 53.298 |
| w19 | 26 | 0.055357 | -4.965 |
| w20 | 13 | -0.043011 | -12.955 |
| w21 | 40 | -0.044909 | -21.719 |
| w22 | 42 | 0.081685 | 6.605 |
| w23 | 40 | 0.10623 | -5.175 |
| w24 | 56 | 0.138427 | 57.62 |
| w25 | 51 | 0.027461 | -4.904 |
| w26 | 40 | 0.034809 | -4.502 |
| w27 | 31 | 0.161235 | 101.041 |
| w28 | 29 | 0.033879 | -2.08 |
| w29 | 41 | 0.14398 | 26.411 |
| w30 | 27 | -0.038573 | -16.603 |
| w31 | 44 | -0.045382 | -16.018 |
| w32 | 31 | -0.069553 | -15.023 |

- TRXUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 67 | 0.015403 | 39.37 |
| w17 | 24 | 0.136251 | 13.813 |
| w18 | 40 | 0.082436 | 9.966 |
| w19 | 44 | 0.147486 | 19.561 |
| w20 | 22 | 0.192127 | 27.993 |
| w21 | 26 | -0.042043 | -14.892 |
| w22 | 58 | 0.082955 | 18.666 |
| w23 | 21 | -0.14006 | -13.254 |
| w24 | 47 | -0.082875 | -0.694 |
| w25 | 38 | 0.06938 | 9.334 |
| w26 | 43 | 0.031035 | 11.778 |
| w27 | 35 | -0.113351 | -7.497 |
| w28 | 4 | 0.020964 | 0.92 |
| w29 | 41 | -0.146783 | -12.255 |
| w30 | 40 | 0.033064 | -9.71 |
| w31 | 39 | -0.193036 | -18.979 |
| w32 | 26 | -0.198697 | -19.91 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 34 | 0.057879 | 15.485 |
| w18 | 43 | 0.063147 | 3.717 |
| w19 | 16 | -0.055304 | -13.299 |
| w20 | 29 | 0.050995 | -10.614 |
| w21 | 16 | -0.121875 | -19.782 |
| w22 | 54 | 0.080399 | 17.703 |
| w23 | 35 | 0.193902 | 15.989 |
| w24 | 72 | 0.166213 | 54.061 |
| w25 | 58 | -0.12605 | -30.791 |
| w26 | 37 | 0.074847 | -3.03 |
| w27 | 41 | 0.057819 | 25.605 |
| w28 | 13 | -0.014631 | -5.086 |
| w29 | 50 | -0.010389 | -9.697 |
| w30 | 34 | -0.047844 | -15.75 |
| w31 | 39 | 0.077347 | 1.188 |
| w32 | 41 | -0.035694 | -21.462 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 25 | -0.131866 | -30.405 |
| w22 | 40 | 0.092356 | 21.705 |
| w23 | 31 | 0.044606 | -6.613 |
| w24 | 57 | 0.06765 | 69.976 |
| w25 | 34 | -0.000979 | -3.927 |
| w26 | 47 | 0.001212 | -9.905 |
| w27 | 40 | 0.024533 | 21.171 |
| w28 | 28 | 0.023513 | -2.715 |
| w29 | 29 | 0.02426 | 3.14 |
| w30 | 33 | 0.065018 | 2.255 |
| w31 | 35 | 0.102922 | 3.66 |
| w32 | 35 | -0.055301 | -21.644 |

- NEARUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 32 | -0.017514 | -14.349 |
| w24 | 51 | 0.089547 | 62.906 |
| w25 | 39 | 0.249187 | 63.145 |
| w26 | 35 | -0.005959 | -5.417 |
| w27 | 42 | 0.080935 | 17.617 |
| w28 | 33 | 0.030214 | -6.311 |
| w29 | 36 | -0.032712 | -9.077 |
| w30 | 39 | 0.139768 | 16.641 |
| w31 | 35 | 0.158282 | 16.625 |
| w32 | 44 | 0.037097 | 30.852 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 55 | 0.065898 | 7.674 |
| w26 | 51 | 0.11455 | 21.179 |
| w27 | 41 | 0.031134 | 33.293 |
| w28 | 46 | 0.03069 | 3.206 |
| w29 | 34 | 0.014152 | 2.153 |
| w30 | 43 | -0.017978 | -17.043 |
| w31 | 16 | 0.165131 | 11.076 |
| w32 | 23 | -0.130548 | -17.843 |

- ZECUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 37 | 0.083973 | 27.149 |
| w7 | 38 | 0.041414 | 4.241 |
| w8 | 30 | 0.083962 | 5.173 |
| w9 | 42 | -0.012609 | -24.637 |
| w10 | 33 | 0.136146 | 17.833 |
| w11 | 53 | 0.184309 | 27.456 |
| w12 | 42 | 0.13515 | 10.524 |
| w13 | 23 | 0.105989 | 28.793 |
| w14 | 40 | -0.111452 | -10.707 |
| w15 | 35 | -0.01036 | -8.074 |
| w16 | 47 | -0.076267 | 9.797 |
| w17 | 41 | 0.217189 | 37.567 |
| w18 | 54 | -0.026934 | -5.312 |
| w19 | 37 | 0.322781 | 65.206 |
| w20 | 27 | -0.004509 | -5.807 |
| w21 | 26 | 0.101965 | 3.565 |
| w22 | 48 | 0.072836 | 10.529 |
| w23 | 32 | 0.003795 | -11.035 |
| w24 | 56 | 0.071434 | 18.059 |
| w25 | 46 | 0.007122 | -10.234 |
| w26 | 45 | -0.048729 | -3.345 |
| w27 | 55 | -0.073571 | 1.397 |
| w28 | 18 | -0.020022 | -6.822 |
| w29 | 33 | -0.057525 | -7.734 |
| w30 | 37 | 0.211406 | 120.394 |
| w31 | 42 | 0.025129 | -0.703 |
| w32 | 37 | -0.056606 | 5.735 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 49 | 0.082418 | 42.291 |
| w7 | 38 | 0.099493 | 9.233 |
| w8 | 47 | 0.094659 | 2.354 |
| w9 | 51 | -0.056334 | -39.691 |
| w10 | 29 | 0.09391 | 13.999 |
| w11 | 43 | 0.098401 | 16.509 |
| w12 | 28 | 0.082869 | 2.639 |
| w13 | 55 | -0.081865 | -13.665 |
| w14 | 27 | 0.155552 | 32.002 |
| w15 | 37 | -0.053269 | -4.445 |
| w16 | 47 | -0.090843 | 6.158 |
| w17 | 37 | 0.122047 | 9.51 |
| w18 | 60 | 0.007914 | -10.724 |
| w19 | 44 | -0.091946 | -18.572 |
| w20 | 37 | 0.034909 | -0.833 |
| w21 | 38 | 0.157376 | 13.874 |
| w22 | 52 | 0.049123 | 6.468 |
| w23 | 47 | 0.23508 | 27.096 |
| w24 | 42 | -0.007799 | -1.726 |
| w25 | 39 | 0.121343 | 4.647 |
| w26 | 48 | 0.038752 | 12.717 |
| w27 | 61 | 0.157442 | 51.184 |
| w28 | 17 | 0.183063 | 25.17 |
| w29 | 52 | -0.087616 | -20.742 |
| w30 | 40 | -0.121735 | -9.612 |
| w31 | 34 | -0.097004 | -17.268 |
| w32 | 40 | 0.045155 | 25.752 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 32 | 0.105287 | 13.562 |
| w18 | 65 | -0.190539 | -19.525 |
| w19 | 15 | -0.01464 | -8.101 |
| w20 | 45 | -0.097402 | -22.623 |
| w21 | 17 | -0.083379 | -28.803 |
| w22 | 33 | -0.010102 | 2.753 |
| w23 | 40 | 0.087563 | -8.455 |
| w24 | 57 | 0.079236 | 12.505 |
| w25 | 40 | 0.077631 | 2.0 |
| w26 | 47 | 0.222247 | 28.378 |
| w27 | 32 | 0.274363 | 165.959 |
| w28 | 29 | 0.211769 | 32.234 |
| w29 | 25 | 0.024162 | 3.865 |
| w30 | 27 | -0.055784 | -15.171 |
| w31 | 25 | 0.146779 | 9.281 |
| w32 | 44 | 0.040783 | 18.403 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 54 | 0.067314 | -4.286 |
| w19 | 37 | -0.020563 | -11.468 |
| w20 | 43 | 0.120684 | 12.833 |
| w21 | 17 | -0.186994 | -28.74 |
| w22 | 42 | 0.006458 | 2.896 |
| w23 | 29 | 0.13532 | 19.737 |
| w24 | 61 | 0.04535 | 36.043 |
| w25 | 54 | -0.105462 | -22.713 |
| w26 | 41 | -0.081834 | -7.577 |
| w27 | 59 | 0.033471 | 36.311 |
| w28 | 27 | 0.130922 | 9.738 |
| w29 | 33 | -0.016168 | 5.708 |
| w30 | 42 | 0.038481 | -10.638 |
| w31 | 29 | 0.112344 | 6.918 |
| w32 | 39 | 0.033915 | 11.907 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 32 | -0.094694 | -32.385 |
| w21 | 29 | 0.040434 | -0.35 |
| w22 | 43 | 0.000657 | 41.806 |
| w23 | 4 | -0.042201 | -1.597 |
| w24 | 75 | 0.113883 | 129.425 |
| w25 | 48 | 0.012677 | -7.609 |
| w26 | 46 | -0.046492 | -12.495 |
| w27 | 46 | 0.114724 | 21.663 |
| w28 | 39 | -0.027303 | -14.974 |
| w29 | 54 | -0.093754 | -12.94 |
| w30 | 34 | -0.057959 | -20.928 |
| w31 | 32 | -0.034225 | -12.01 |
| w32 | 57 | 0.012879 | 15.872 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 39 | 0.146147 | 31.96 |
| w23 | 40 | -0.0667 | -14.758 |
| w24 | 54 | 0.023251 | 18.787 |
| w25 | 53 | -0.00974 | -10.494 |
| w26 | 40 | -0.029672 | -14.564 |
| w27 | 31 | -0.109032 | -13.422 |
| w28 | 40 | -0.053769 | -13.486 |
| w29 | 44 | -0.077046 | -7.821 |
| w30 | 36 | 0.02582 | -5.583 |
| w31 | 29 | 0.026882 | -3.015 |
| w32 | 45 | 0.026875 | -1.476 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 30 | -0.003999 | -6.803 |
| w29 | 42 | 0.005567 | -2.354 |
| w30 | 40 | -0.016276 | -18.968 |
| w31 | 28 | 0.043209 | -1.978 |
| w32 | 47 | -0.050534 | 3.383 |

- FILUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 37 | -0.044857 | -20.549 |
| w19 | 54 | 0.05919 | -8.541 |
| w20 | 34 | -0.084906 | -23.593 |
| w21 | 30 | -0.180164 | -36.559 |
| w22 | 54 | 0.152495 | 45.52 |
| w23 | 33 | 0.020307 | -13.8 |
| w24 | 50 | -0.011757 | 16.395 |
| w25 | 54 | -0.008626 | -9.742 |
| w26 | 50 | 0.192594 | 15.521 |
| w27 | 56 | 0.068515 | 28.538 |
| w28 | 28 | 0.081535 | 2.376 |
| w29 | 38 | 0.068597 | 1.144 |
| w30 | 30 | 0.130029 | 27.571 |
| w31 | 32 | 0.080151 | 1.739 |
| w32 | 38 | -0.177844 | -29.313 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 53 | -0.059422 | -15.183 |
| w19 | 30 | 0.071815 | -2.302 |
| w20 | 32 | -0.058807 | -24.543 |
| w21 | 35 | -0.002711 | -12.594 |
| w22 | 28 | 0.195272 | 74.151 |
| w23 | 22 | 0.006776 | -5.573 |
| w24 | 52 | 0.070473 | 29.814 |
| w25 | 43 | 0.077238 | 13.204 |
| w26 | 25 | -0.087368 | -18.602 |
| w27 | 47 | 0.062891 | 15.427 |
| w28 | 38 | 0.10985 | 2.314 |
| w29 | 41 | 0.005941 | -3.643 |
| w30 | 30 | -0.181768 | -35.24 |
| w31 | 21 | 0.147152 | 6.594 |
| w32 | 43 | -0.029593 | -18.663 |

- TAOUSD: 4 of 32 windows run. 28 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w29 | 25 | -0.135637 | -18.716 |
| w30 | 37 | 0.100277 | 18.305 |
| w31 | 43 | 0.016773 | 4.656 |
| w32 | 27 | 0.005539 | 0.749 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 30 | 0.012786 | 30.053 |
| w16 | 33 | -0.077789 | 2.683 |
| w17 | 21 | 0.114117 | 6.343 |
| w18 | 26 | -0.122234 | -17.239 |
| w19 | 24 | -0.182608 | -29.664 |
| w20 | 48 | -0.018306 | -15.887 |
| w21 | 16 | 0.213159 | 59.015 |
| w22 | 46 | 0.014539 | 7.406 |
| w23 | 38 | 0.13301 | 14.618 |
| w24 | 42 | 0.103354 | 29.808 |
| w25 | 46 | 0.121725 | 47.012 |
| w26 | 36 | 0.078736 | 7.653 |
| w27 | 37 | 0.1265 | 58.43 |
| w28 | 33 | -0.001369 | -8.875 |
| w29 | 51 | -0.104833 | -13.395 |
| w30 | 13 | 0.01131 | -2.56 |
| w31 | 41 | -0.00734 | -5.931 |
| w32 | 33 | 0.046925 | -4.773 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 200 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 23 | 0.358351 | 133.094 |
| w26 | 51 | -0.067238 | -9.214 |
| w27 | 33 | 0.189399 | 65.945 |
| w28 | 35 | 0.016335 | -7.778 |
| w29 | 31 | 0.157585 | 25.389 |
| w30 | 33 | -0.038446 | -13.929 |
| w31 | 40 | -0.008533 | -1.46 |
| w32 | 44 | 0.028299 | -4.257 |

