# Backtest of 032-01.b1.b1.e1_tight-range-breakout-ten-days_1d

- Plan: `../../../../../03_test_plan/night7c_rangefail_run/plans/032-01.b1.b1.e1_tight-range-breakout-ten-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, ONDO, FIL, GRT, TAO, DOGE, PEPE as BTCUSD, LTCUSD, XRPUSD, BCHUSD, ETHUSD, ADAUSD, ATOMUSD, ALGOUSD, TRXUSD, DOTUSD, AVAXUSD, NEARUSD, SUIUSD, ZECUSD, XMRUSD, CRVUSD, AAVEUSD, INJUSD, LDOUSD, ONDOUSD, FILUSD, GRTUSD, TAOUSD, DOGEUSD, PEPEUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.016156 | -0.43 |
| w2 | 1 | 0.249198 | 25.56 |
| w3 | 11 | 0.022058 | 28.279 |
| w4 | 4 | 0.03141 | 0.148 |
| w5 | 8 | 0.048744 | 15.24 |
| w6 | 4 | 0.081673 | 6.227 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | -0.075916 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.035727 | 0.718 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 3 | -0.022276 | 0.935 |
| w14 | 4 | -0.300606 | -8.07 |
| w15 | 2 | -0.04984 | 8.455 |
| w16 | 2 | -0.06951 | -21.521 |
| w17 | 4 | -0.018956 | 1.851 |
| w18 | 4 | -0.16011 | 0.286 |
| w19 | 2 | 0.030341 | -2.386 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.006718 | 8.546 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.092011 | 1.195 |
| w25 | 7 | -0.066562 | 1.008 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.00555 | 23.149 |
| w28 | 0 | None | 0.0 |
| w29 | 8 | -0.0863 | -1.809 |
| w30 | 0 | None | 0.0 |
| w31 | 3 | -0.069407 | -2.354 |
| w32 | 4 | 0.22626 | 7.0 |

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 2 | 0.244712 | 0.734 |
| w2 | 0 | None | 0.0 |
| w3 | 1 | -0.114192 | -0.857 |
| w4 | 0 | -0.070064 | 0.0 |
| w5 | 5 | -0.016126 | -1.714 |
| w6 | 5 | -0.034207 | 8.606 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 7 | -0.096373 | 2.327 |
| w11 | 5 | -0.01835 | -0.772 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.030537 | 0.0 |
| w14 | 2 | -0.05316 | 0.3 |
| w15 | 4 | -0.041525 | 8.088 |
| w16 | 4 | 0.057614 | -4.414 |
| w17 | 4 | -0.064555 | -9.785 |
| w18 | 4 | -0.061271 | -3.626 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.033585 | -1.815 |
| w22 | 5 | -0.14285 | -3.83 |
| w23 | 2 | -0.094336 | -1.058 |
| w24 | 1 | -0.119227 | -4.626 |
| w25 | 4 | 0.017521 | -1.275 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | -0.047963 | 13.13 |
| w28 | 0 | None | 0.0 |
| w29 | 4 | 0.0276 | -2.015 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.130042 | -11.203 |

- XRPUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 162 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | 0.017838 | 0.0 |
| w10 | 2 | -0.083755 | -2.122 |
| w11 | 0 | 0.097857 | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.094982 | 3.047 |
| w14 | 2 | 0.192524 | 8.199 |
| w15 | 3 | 0.150661 | 57.781 |
| w16 | 3 | 0.011136 | 9.884 |
| w17 | 0 | 0.086432 | 0.0 |
| w18 | 2 | -0.133383 | -8.371 |
| w19 | 0 | None | 0.0 |
| w21 | 2 | -0.06407 | 3.441 |
| w22 | 3 | -0.17779 | 1.248 |
| w23 | 2 | -0.153277 | -0.392 |
| w24 | 4 | 0.063474 | 14.976 |
| w25 | 2 | -0.130847 | -0.227 |
| w26 | 0 | 0.010559 | 0.0 |
| w27 | 2 | 0.098633 | 12.445 |
| w28 | 2 | 0.050028 | -0.326 |
| w29 | 2 | 0.17478 | 3.344 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | 0.384313 | 0.0 |

- BCHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | -0.050719 | 0.0 |
| w9 | 0 | -0.014692 | 0.0 |
| w10 | 5 | 0.071171 | 23.488 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.086974 | 0.0 |
| w14 | 2 | 0.077097 | 2.645 |
| w15 | 2 | -0.078763 | -0.892 |
| w16 | 6 | 0.097344 | 0.542 |
| w17 | 4 | 0.037366 | -0.427 |
| w18 | 2 | -0.220939 | -5.114 |
| w19 | 2 | -0.0673 | -0.006 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.118076 | 4.361 |
| w23 | 0 | 0.032395 | 0.0 |
| w24 | 1 | -0.122909 | -3.503 |
| w25 | 2 | 0.007983 | 1.292 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.112034 | 2.337 |
| w28 | 0 | None | 0.0 |
| w29 | 7 | -0.260076 | 0.941 |
| w30 | 1 | -0.128169 | -0.914 |
| w31 | 1 | -0.057365 | -1.299 |
| w32 | 1 | -0.075977 | -1.572 |

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 4 | 0.080029 | -5.146 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | -0.045997 | -0.305 |
| w5 | 1 | -0.006012 | 2.152 |
| w6 | 6 | 0.223975 | 30.467 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.059213 | -0.825 |
| w11 | 4 | 0.171575 | 11.153 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.004918 | 0.0 |
| w14 | 4 | 0.03813 | 29.929 |
| w15 | 6 | 0.058057 | 12.6 |
| w16 | 10 | 0.081003 | 16.108 |
| w17 | 5 | 0.006734 | 31.181 |
| w18 | 3 | -0.08653 | -3.22 |
| w19 | 2 | 0.061088 | -1.162 |
| w20 | 0 | 0.0012 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.046581 | 2.881 |
| w23 | 1 | -0.140053 | -1.557 |
| w24 | 6 | 0.024214 | 3.929 |
| w25 | 6 | 0.088749 | 10.697 |
| w26 | 2 | -0.033606 | -0.236 |
| w27 | 4 | 0.101502 | 4.418 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.094306 | 26.822 |
| w30 | 0 | None | 0.0 |
| w31 | 1 | -0.065317 | -1.43 |
| w32 | 2 | 0.007984 | 2.032 |

- ADAUSD: 22 of 32 windows run. 10 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days); w10 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 2 | 0.096126 | 2.909 |
| w14 | 4 | -0.078226 | 15.739 |
| w15 | 3 | 0.101355 | 4.267 |
| w16 | 4 | 0.243769 | 22.871 |
| w17 | 7 | 0.02495 | 0.398 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.049875 | -3.883 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.041736 | -2.419 |
| w23 | 0 | None | 0.0 |
| w24 | 2 | 0.034491 | 11.768 |
| w25 | 2 | -0.086505 | 1.137 |
| w26 | 0 | None | 0.0 |
| w27 | 3 | 0.327607 | 14.558 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.104115 | -1.587 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.020073 | -1.728 |

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 1 | -0.015609 | -3.483 |
| w14 | 7 | 0.056127 | 4.643 |
| w15 | 1 | None | -0.037 |
| w16 | 3 | -0.070246 | -17.516 |
| w17 | 4 | 0.035814 | -1.092 |
| w18 | 2 | -0.08176 | 1.432 |
| w19 | 0 | 0.011261 | 0.0 |
| w20 | 1 | -0.018513 | -2.789 |
| w21 | 3 | 0.215475 | 2.121 |
| w22 | 0 | 0.041773 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | -0.012319 | 0.0 |
| w25 | 2 | -0.090889 | 0.4 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.030559 | 21.007 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.033759 | -2.227 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.089296 | -0.487 |

- ALGOUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | None | 0.0 |
| w16 | 6 | -0.082006 | 12.02 |
| w17 | 2 | 0.097274 | -0.248 |
| w18 | 2 | 0.035596 | 6.733 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 3 | -0.000668 | -6.941 |
| w22 | 0 | 0.032117 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.043299 | 11.684 |
| w25 | 2 | 0.06014 | 0.02 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.005226 | 3.891 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.047444 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | -0.047197 | 0.0 |
| w32 | 0 | -0.057122 | 0.0 |

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 4 | -0.001368 | 0.552 |
| w16 | 2 | -0.15736 | 3.674 |
| w17 | 2 | 0.013244 | 0.157 |
| w18 | 5 | -0.231458 | -6.777 |
| w19 | 2 | 0.031373 | -6.024 |
| w20 | 2 | -0.261614 | -2.524 |
| w21 | 0 | None | 0.0 |
| w22 | 6 | -0.093449 | 4.323 |
| w23 | 5 | 0.113716 | -7.368 |
| w24 | 5 | -0.041534 | 6.698 |
| w25 | 4 | 0.006331 | 5.369 |
| w26 | 4 | 0.266526 | 8.885 |
| w27 | 5 | -0.039158 | -5.223 |
| w28 | 1 | -0.032227 | -2.145 |
| w29 | 8 | -0.133859 | 8.479 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | -0.124164 | -1.534 |
| w32 | 0 | None | 0.0 |

- DOTUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 0 | -0.045078 | 0.0 |
| w18 | 4 | -0.018827 | 1.139 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.042132 | -1.766 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.087743 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.107291 | 0.0 |
| w25 | 2 | -0.002974 | -1.486 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | 0.238298 | 1.133 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.135593 | -0.439 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- AVAXUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.082186 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.042709 | 0.0 |
| w25 | 2 | 0.174845 | 2.921 |
| w26 | 0 | None | 0.0 |
| w27 | 6 | 0.071327 | 4.663 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.087581 | -1.756 |
| w30 | 2 | 0.084266 | -1.077 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.103084 | -1.132 |

- NEARUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | 0.14143 | 0.0 |
| w25 | 3 | 0.011759 | 16.522 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.149886 | 2.436 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | -0.119785 | 0.0 |
| w30 | 1 | -0.025683 | -3.787 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | 0.136645 | 6.352 |

- SUIUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 7 | -0.014257 | -10.239 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.066336 | 9.091 |
| w28 | 2 | 0.05502 | -1.208 |
| w29 | 0 | -0.062043 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 3 | -0.098565 | -4.235 |

- ZECUSD: 28 of 32 windows run. 4 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w5 | 2 | 0.633196 | 48.178 |
| w6 | 2 | 0.181525 | 4.579 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | 0.060108 | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.246286 | 1.668 |
| w11 | 4 | 0.084888 | -0.014 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.162392 | 0.0 |
| w14 | 4 | -0.02973 | 7.81 |
| w15 | 1 | 0.018758 | -0.641 |
| w16 | 6 | -0.018262 | 1.308 |
| w17 | 6 | 0.013444 | -3.719 |
| w18 | 1 | -0.137868 | -2.122 |
| w19 | 2 | 0.038795 | -1.073 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 1 | -0.038609 | -4.36 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.145613 | -9.825 |
| w25 | 0 | -0.088681 | 0.0 |
| w26 | 0 | 0.045751 | 0.0 |
| w27 | 4 | 0.02299 | 4.85 |
| w28 | 0 | None | 0.0 |
| w29 | 3 | -0.093856 | -0.635 |
| w30 | 2 | -0.082707 | 1.654 |
| w31 | 2 | 0.035156 | -1.248 |
| w32 | 4 | 0.215045 | 5.946 |

- XMRUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 2 | 0.141957 | 8.029 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 2 | 0.215541 | 2.924 |
| w11 | 4 | 0.112141 | 2.083 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | -0.032699 | 0.0 |
| w14 | 5 | -0.147611 | 23.732 |
| w15 | 4 | -0.012764 | 7.778 |
| w16 | 6 | -0.059233 | 15.983 |
| w17 | 4 | 0.077085 | -7.576 |
| w18 | 0 | None | 0.0 |
| w19 | 4 | -0.084867 | -1.409 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.085792 | 5.171 |
| w23 | 0 | -0.057586 | 0.0 |
| w24 | 5 | -0.219907 | -6.158 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.106285 | 5.442 |
| w27 | 3 | 0.04959 | 7.004 |
| w28 | 2 | 0.119204 | 1.49 |
| w29 | 0 | None | 0.0 |
| w30 | 5 | -0.151741 | -6.438 |
| w31 | 3 | 0.064528 | -1.209 |
| w32 | 4 | -0.029038 | -0.025 |

- CRVUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days); w16 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.059512 | -0.788 |
| w18 | 6 | -0.027207 | -3.578 |
| w19 | 1 | -0.092195 | -3.409 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | -0.05324 | -2.392 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.103059 | -2.675 |
| w25 | 2 | -0.096345 | 2.968 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | -0.104599 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.00389 | -0.829 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 4 | -0.066515 | 4.823 |

- AAVEUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | -0.025624 | 0.0 |
| w20 | 0 | -0.058541 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 2 | 0.154051 | 4.422 |
| w23 | 0 | -0.08431 | 0.0 |
| w24 | 6 | -0.149908 | -4.547 |
| w25 | 0 | -0.039306 | 0.0 |
| w26 | 4 | 0.182488 | -1.774 |
| w27 | 7 | -0.041259 | 2.62 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | -0.004886 | -2.958 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.108096 | 0.347 |

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 0 | -0.068634 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 5 | -0.077467 | 13.33 |
| w23 | 2 | -0.043085 | -3.567 |
| w24 | 2 | 0.177675 | 10.644 |
| w25 | 1 | -0.107963 | -7.533 |
| w26 | 1 | -0.125573 | -5.862 |
| w27 | 4 | -0.07661 | -1.5 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.099504 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 2 | 0.040992 | -0.949 |
| w32 | 3 | -0.013141 | 1.492 |

- LDOUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 0 | -0.041818 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | 0.018469 | 2.014 |
| w25 | 1 | -0.086364 | -3.397 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.062631 | 2.815 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.055287 | 0.632 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | -0.044322 | 0.0 |
| w32 | 0 | None | 0.0 |

- ONDOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26 (the coin's first 90 days); w27 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.242079 | 2.99 |

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 1 | -0.063424 | -0.338 |
| w18 | 2 | 0.186855 | -1.064 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | -0.135553 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | -0.045897 | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.045336 | 2.258 |
| w25 | 3 | -0.01938 | -1.338 |
| w26 | 0 | None | 0.0 |
| w27 | 2 | -0.017174 | 8.149 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | -0.119434 | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.109686 | -2.179 |

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 4 | 0.084907 | 2.818 |
| w23 | 0 | None | 0.0 |
| w24 | 5 | -0.109333 | 3.997 |
| w25 | 3 | -0.067769 | 0.569 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | -0.018755 | 8.38 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | 0.017442 | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TAOUSD: 5 of 32 windows run. 27 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w28 | 0 | -0.044037 | 0.0 |
| w29 | 0 | 0.087466 | 0.0 |
| w30 | 0 | -0.033267 | 0.0 |
| w31 | 0 | -0.000296 | 0.0 |
| w32 | 1 | -0.150159 | -1.428 |

- DOGEUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 0 | -0.088687 | 0.0 |
| w16 | 4 | 0.168488 | 72.663 |
| w17 | 1 | -0.059826 | -0.809 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 1 | -0.154522 | -4.576 |
| w21 | 2 | 0.119487 | 8.113 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | -0.145945 | 0.0 |
| w24 | 5 | -0.230056 | 1.248 |
| w25 | 2 | 0.242089 | 14.269 |
| w26 | 0 | None | 0.0 |
| w27 | 4 | 0.040755 | 8.865 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | -0.127646 | -0.838 |
| w30 | 1 | -0.074896 | -6.369 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | -0.054718 | -0.507 |

- PEPEUSD: 8 of 32 windows run. 24 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23 (the coin's first 90 days); w24 (the coin's history is shorter than the plan's warm-up: 162 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w25 | 0 | 0.342426 | 0.0 |
| w26 | 2 | -0.081613 | 1.521 |
| w27 | 3 | 0.367739 | 12.099 |
| w28 | 0 | None | 0.0 |
| w29 | 1 | 0.008498 | -1.95 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | -0.036601 | 0.0 |
| w32 | 3 | 0.209409 | -1.468 |

