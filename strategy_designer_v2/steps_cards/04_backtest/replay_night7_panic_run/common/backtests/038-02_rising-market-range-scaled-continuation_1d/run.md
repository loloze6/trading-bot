# Backtest of 038-02_rising-market-range-scaled-continuation_1d

- Plan: `../../../../../03_test_plan/replay_night7_panic_run/plans/038-02_rising-market-range-scaled-continuation_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 49 | -0.128652 | -1.55 |
| w2 | 38 | 0.181218 | 78.0 |
| w3 | 58 | -0.102962 | 26.66 |
| w4 | 55 | 0.004758 | -7.289 |
| w5 | 52 | 0.09714 | 71.194 |
| w6 | 53 | 0.080893 | 66.651 |
| w7 | 10 | -0.055261 | -5.641 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 4 | -0.119382 | -3.65 |
| w11 | 50 | 0.087123 | 53.74 |
| w12 | 6 | 0.068659 | 3.136 |
| w13 | 4 | -0.097728 | -10.676 |
| w14 | 37 | -0.063616 | 10.319 |
| w15 | 57 | 0.046569 | 74.892 |
| w16 | 59 | 0.029266 | 35.926 |
| w17 | 4 | -0.004423 | -7.926 |
| w18 | 16 | -0.267878 | -19.256 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | 0.107419 | 31.711 |
| w23 | 35 | 0.045887 | 4.983 |
| w24 | 23 | 0.013196 | 15.326 |
| w25 | 47 | 0.105662 | 68.073 |
| w26 | 22 | -0.077654 | -12.264 |
| w27 | 28 | 0.006241 | 19.836 |
| w28 | 26 | -0.098231 | -17.745 |
| w29 | 46 | -0.060319 | -11.11 |
| w30 | 21 | 0.162726 | 15.371 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | -0.083944 | 0.0 |
| w2 | 31 | -0.029573 | -1.735 |
| w3 | 0 | None | 0.0 |
| w4 | 7 | 0.003509 | 1.912 |
| w5 | 47 | -0.061839 | 30.333 |
| w6 | 37 | 0.169972 | 79.503 |
| w7 | 18 | -0.03329 | -9.629 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 13 | 0.002472 | 5.524 |
| w11 | 41 | 0.029205 | 1.182 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.062743 | -13.486 |
| w14 | 6 | -0.014428 | -1.626 |
| w15 | 25 | 0.077045 | 18.769 |
| w16 | 51 | -0.069073 | 16.425 |
| w17 | 6 | 0.003272 | 1.76 |
| w18 | 3 | -0.163115 | -6.289 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 9 | -0.089807 | -4.113 |
| w22 | 46 | -0.063212 | -0.509 |
| w23 | 9 | -0.044772 | -11.997 |
| w24 | 0 | None | 0.0 |
| w25 | 19 | -0.065503 | 2.552 |
| w26 | 11 | -0.108851 | -8.797 |
| w27 | 13 | 0.070532 | 16.376 |
| w28 | 23 | -0.035069 | -11.587 |
| w29 | 11 | -0.138722 | -20.428 |
| w30 | 14 | -0.128678 | -18.656 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8 (the coin's history is shorter than the plan's warm-up: 440 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 15 | -0.062455 | -6.95 |
| w12 | 0 | None | 0.0 |
| w13 | 1 | -0.079578 | -7.108 |
| w14 | 6 | -0.072052 | -2.252 |
| w15 | 40 | 0.205552 | 137.204 |
| w16 | 27 | 0.075721 | 68.608 |
| w17 | 13 | -0.135426 | -12.8 |
| w18 | 14 | -0.161331 | -7.181 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | -0.111154 | 0.0 |
| w22 | 12 | -0.098298 | -2.996 |
| w23 | 35 | -0.015937 | 13.601 |
| w24 | 20 | -0.178532 | -13.417 |
| w25 | 6 | -0.111944 | -2.019 |
| w26 | 0 | None | 0.0 |
| w27 | 12 | 0.164845 | 20.391 |
| w28 | 29 | -0.123749 | -18.802 |
| w29 | 19 | -0.145197 | -9.121 |
| w30 | 15 | 0.021789 | -0.264 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 0 | None | 0.0 |
| w11 | 45 | -0.017241 | -6.155 |
| w12 | 0 | None | 0.0 |
| w13 | 9 | -0.106551 | -10.6 |
| w14 | 5 | -0.123407 | -7.217 |
| w15 | 12 | -0.014262 | -18.189 |
| w16 | 45 | 0.004192 | 37.256 |
| w17 | 4 | -0.056744 | -5.728 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.004268 | 3.036 |
| w23 | 10 | -0.152201 | -7.824 |
| w24 | 47 | 0.001543 | -1.656 |
| w25 | 29 | 0.156422 | 62.151 |
| w26 | 16 | 0.04054 | 3.335 |
| w27 | 11 | -0.01478 | 1.548 |
| w28 | 16 | -0.0722 | -9.728 |
| w29 | 28 | -0.175168 | -18.02 |
| w30 | 23 | -0.008079 | -6.354 |
| w31 | 10 | -0.080835 | -15.909 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 29 of 32 windows run. 3 left out by the data use (common/data_use.md, section 3): w1, w2, w3 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w4 | 19 | 0.229404 | 161.361 |
| w5 | 44 | 0.051026 | 55.353 |
| w6 | 42 | 0.09899 | 69.611 |
| w7 | 22 | 0.048765 | 4.54 |
| w8 | 2 | 0.016129 | -0.299 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.016824 | -0.018 |
| w11 | 42 | 0.059246 | 22.531 |
| w12 | 0 | None | 0.0 |
| w13 | 4 | -0.192391 | -19.539 |
| w14 | 42 | 0.101238 | 70.013 |
| w15 | 55 | 0.047376 | 25.865 |
| w16 | 50 | -0.017491 | 60.059 |
| w17 | 26 | -0.006227 | 4.701 |
| w18 | 58 | -0.131841 | -11.891 |
| w19 | 2 | 0.001737 | -0.24 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 33 | -0.043749 | 5.472 |
| w23 | 30 | -0.037322 | -5.777 |
| w24 | 18 | -0.061209 | -5.443 |
| w25 | 51 | 0.104803 | 51.518 |
| w26 | 16 | 0.094542 | 9.747 |
| w27 | 16 | -0.117987 | -3.428 |
| w28 | 13 | -0.06894 | -15.838 |
| w29 | 16 | -0.073342 | 2.356 |
| w30 | 24 | -0.045825 | -13.413 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ADAUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 9 | -0.13584 | -17.583 |
| w14 | 39 | 0.137009 | 60.314 |
| w15 | 26 | -0.141882 | -15.512 |
| w16 | 38 | 0.074737 | 73.735 |
| w17 | 36 | 0.025736 | 37.718 |
| w18 | 19 | -0.031219 | -10.402 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.086198 | -7.941 |
| w23 | 10 | -0.100735 | -22.993 |
| w24 | 18 | 0.091573 | 26.821 |
| w25 | 36 | 0.120278 | 8.161 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.068026 | 1.487 |
| w28 | 16 | 0.028072 | 1.955 |
| w29 | 1 | -0.090074 | -0.965 |
| w30 | 16 | 0.040273 | -1.842 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ATOMUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12, w13, w14 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 41 | -0.04455 | -2.391 |
| w16 | 42 | 0.022799 | 41.898 |
| w17 | 6 | -0.016967 | -1.906 |
| w18 | 28 | -0.133339 | -21.966 |
| w19 | 8 | -0.2161 | -14.01 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.102369 | -0.022 |
| w23 | 0 | None | 0.0 |
| w24 | 11 | -0.192367 | -10.493 |
| w25 | 38 | 0.010173 | -16.578 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.177784 | -4.24 |
| w28 | 11 | -0.016759 | -6.003 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ALGOUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 11 | -0.057571 | -8.017 |
| w18 | 31 | -0.168837 | -20.961 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 16 | 0.114784 | 19.042 |
| w25 | 35 | 0.0373 | -3.527 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.004277 | 1.822 |
| w28 | 14 | 0.009737 | -4.858 |
| w29 | 3 | -0.138919 | -5.554 |
| w30 | 8 | -0.042467 | -6.335 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 34 | -0.031894 | -1.853 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 20 | -0.027358 | -2.481 |
| w23 | 56 | -0.115846 | -19.0 |
| w24 | 60 | -0.069674 | 18.974 |
| w25 | 41 | 0.089435 | 21.777 |
| w26 | 14 | -0.00538 | -0.406 |
| w27 | 53 | 0.058451 | 85.556 |
| w28 | 45 | -0.168667 | -14.541 |
| w29 | 65 | -0.090702 | 5.432 |
| w30 | 16 | 0.027368 | -0.751 |
| w31 | 16 | -0.01935 | 0.142 |
| w32 | 58 | 0.126324 | 0.413 |

- DOTUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.168605 | -5.515 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.014482 | 3.199 |
| w25 | 43 | 0.038861 | -12.478 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.139698 | -3.902 |
| w28 | 8 | 0.017946 | -2.2 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 10 of 32 windows run. 22 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20, w21, w22 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w23 | 3 | -0.072534 | -3.087 |
| w24 | 18 | 0.203939 | 32.074 |
| w25 | 43 | 0.065115 | 17.595 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | -0.167037 | -6.595 |
| w28 | 11 | -0.00102 | -7.921 |
| w29 | 1 | -0.118386 | -2.815 |
| w30 | 16 | 0.103692 | 10.089 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- NEARUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days); w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 17 | 0.153836 | 26.815 |
| w25 | 45 | 0.018067 | 14.231 |
| w26 | 11 | -0.069393 | -11.479 |
| w27 | 8 | -0.08932 | -3.806 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 7 | -0.007267 | 0.127 |
| w31 | 0 | None | 0.0 |
| w32 | 21 | -0.103388 | -4.82 |

- SUIUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 36 | -0.014656 | 22.265 |
| w28 | 15 | -0.039115 | -9.522 |
| w29 | 8 | -0.142897 | -9.641 |
| w30 | 10 | 0.006972 | -4.72 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ZECUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 13 | 0.012959 | -3.299 |
| w12 | 0 | None | 0.0 |
| w13 | 7 | -0.124911 | -5.362 |
| w14 | 38 | -0.137477 | -4.108 |
| w15 | 9 | -0.169052 | -14.155 |
| w16 | 44 | 0.056318 | 46.962 |
| w17 | 7 | 0.035379 | 0.534 |
| w18 | 10 | 0.104201 | 11.722 |
| w19 | 4 | -0.061069 | -3.111 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.135586 | 0.0 |
| w25 | 1 | -0.040027 | -3.467 |
| w26 | 9 | 0.190376 | 14.667 |
| w27 | 25 | 0.052584 | 24.661 |
| w28 | 5 | -0.019465 | -1.667 |
| w29 | 1 | -0.109548 | -2.682 |
| w30 | 53 | 0.087506 | 109.719 |
| w31 | 6 | -0.102938 | -10.701 |
| w32 | 17 | 0.028761 | 21.537 |

- XMRUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 42 | -0.002735 | 1.795 |
| w12 | 0 | None | 0.0 |
| w13 | 6 | -0.113093 | -16.604 |
| w14 | 46 | -0.171612 | 5.831 |
| w15 | 65 | -0.17657 | 2.019 |
| w16 | 51 | -0.063471 | 33.9 |
| w17 | 7 | -0.028071 | -3.287 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 15 | -0.107376 | -13.503 |
| w23 | 7 | -0.075686 | -3.159 |
| w24 | 23 | -0.135302 | -13.769 |
| w25 | 1 | -0.095618 | -2.353 |
| w26 | 23 | -0.02354 | -1.581 |
| w27 | 18 | -0.053795 | -0.986 |
| w28 | 45 | -0.079785 | 7.828 |
| w29 | 40 | 0.041167 | -11.665 |
| w30 | 32 | -0.150018 | -4.635 |
| w31 | 8 | 0.279317 | 43.786 |
| w32 | 4 | 0.125828 | 24.488 |

- CRVUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16, w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 6 | 0.029927 | -1.135 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 23 | -0.088356 | -3.489 |
| w23 | 1 | -0.079657 | -6.117 |
| w24 | 0 | None | 0.0 |
| w25 | 11 | -0.016042 | 1.607 |
| w26 | 0 | None | 0.0 |
| w27 | 8 | 0.004379 | 2.968 |
| w28 | 10 | -0.129603 | -14.874 |
| w29 | 22 | -0.107105 | -15.901 |
| w30 | 9 | -0.045201 | -7.822 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | None | -0.118 |

- AAVEUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | -0.07966 | -3.117 |
| w23 | 0 | None | 0.0 |
| w24 | 17 | -0.094671 | -11.268 |
| w25 | 40 | 0.042059 | -5.716 |
| w26 | 0 | None | 0.0 |
| w27 | 51 | -0.096142 | 7.476 |
| w28 | 19 | -0.159661 | -14.328 |
| w29 | 20 | -0.046866 | -3.103 |
| w30 | 11 | -0.046901 | -7.429 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- INJUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 27 | 0.015411 | 23.454 |
| w23 | 34 | -0.028761 | -3.354 |
| w24 | 42 | 0.184119 | 156.19 |
| w25 | 34 | -0.03131 | -7.973 |
| w26 | 0 | None | 0.0 |
| w27 | 13 | -0.089459 | -1.444 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.172726 | -13.073 |
| w30 | 11 | -0.00123 | -4.268 |
| w31 | 0 | None | 0.0 |
| w32 | 23 | -0.094864 | -14.386 |

- LDOUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 18 | -0.073768 | -7.441 |
| w25 | 32 | -0.064058 | -17.088 |
| w26 | 0 | None | 0.0 |
| w27 | 5 | -0.003652 | -1.018 |
| w28 | 18 | -0.036061 | -5.353 |
| w29 | 0 | None | 0.0 |
| w30 | 14 | -0.065355 | -6.362 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 3 of 32 windows run. 29 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27, w28, w29 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | 0.028012 | 4.627 |

- FILUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 12 | -0.050752 | -1.764 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.106392 | -0.175 |
| w25 | 34 | 0.066099 | 8.128 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.152414 | -2.615 |
| w28 | 9 | 0.029907 | -1.619 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 18 | -0.035901 | -0.219 |
| w23 | 10 | 0.081277 | 5.911 |
| w24 | 17 | -0.124406 | -3.737 |
| w25 | 33 | 0.135153 | 47.879 |
| w26 | 15 | -0.019098 | -6.126 |
| w27 | 3 | -0.142945 | -3.56 |
| w28 | 8 | 0.051306 | -1.627 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 2 of 32 windows run. 30 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days); w28, w29, w30 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 26 | 0.024484 | 4.88 |
| w18 | 6 | -0.076196 | -3.486 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | 0.007237 | 0.128 |
| w22 | 11 | -0.079559 | -1.083 |
| w23 | 0 | None | 0.0 |
| w24 | 20 | -0.023943 | 2.082 |
| w25 | 41 | 0.14998 | 65.496 |
| w26 | 11 | -0.072384 | -3.992 |
| w27 | 13 | 0.227377 | 47.242 |
| w28 | 14 | 0.099028 | 6.202 |
| w29 | 1 | -0.088595 | -1.552 |
| w30 | 15 | 0.054761 | 2.508 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- PEPEUSD: 6 of 32 windows run. 26 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24, w25, w26 (the coin's history is shorter than the plan's warm-up: 440 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w27 | 13 | -0.091141 | -0.225 |
| w28 | 8 | -0.016844 | -5.034 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

