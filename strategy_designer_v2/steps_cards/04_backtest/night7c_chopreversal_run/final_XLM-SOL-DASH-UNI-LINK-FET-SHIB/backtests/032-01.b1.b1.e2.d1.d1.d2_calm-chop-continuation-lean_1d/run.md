# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 24 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6 (the coin's history is shorter than the plan's warm-up: 228 days asked); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w9 | 34 | 0.084762 | 18.539 |
| w10 | 28 | 0.15547 | 21.909 |
| w11 | 29 | 0.037282 | 7.829 |
| w12 | 29 | -0.068097 | -15.745 |
| w13 | 18 | 0.131907 | 10.145 |
| w14 | 25 | -0.020535 | -20.386 |
| w15 | 31 | 0.102817 | 103.696 |
| w16 | 30 | 0.176936 | 6.217 |
| w17 | 40 | 0.002312 | 15.812 |
| w18 | 48 | -0.118191 | -16.202 |
| w19 | 27 | 0.04203 | -10.819 |
| w20 | 41 | -0.030603 | 1.472 |
| w21 | 38 | 0.017884 | 25.821 |
| w22 | 31 | 0.008086 | -7.733 |
| w23 | 31 | 0.104747 | 6.381 |
| w24 | 36 | -0.026909 | 2.583 |
| w25 | 36 | -0.020517 | 14.362 |
| w26 | 37 | -0.027516 | -28.375 |
| w27 | 31 | -0.029538 | -48.483 |
| w28 | 41 | -0.072301 | -1.59 |
| w29 | 26 | 0.185993 | 67.865 |
| w30 | 43 | -0.069527 | 7.099 |
| w31 | 36 | -0.102574 | -34.007 |
| w32 | 34 | -0.09244 | -50.094 |

- w8 not run: the engine stopped.

```
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/user/trading-bot/trading-bot/core/backtester.py", line 368, in simulate_on_loaded_data
    raise AssertionError(bot.warmup_not_ready)
AssertionError: warmup_prefetch: strategy not ready after 74 warm-up bars -- required_bars=114. 2x-required_bars was insufficient for this config; investigate before proceeding.
```

- SOLUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 38 | -0.019863 | -22.595 |
| w21 | 34 | 0.080964 | -43.78 |
| w22 | 31 | 0.117785 | 19.229 |
| w23 | 38 | 0.067306 | 20.69 |
| w24 | 27 | 0.033045 | -0.866 |
| w25 | 20 | 0.019987 | -0.461 |
| w26 | 36 | -0.033485 | -13.898 |
| w27 | 30 | -0.000894 | 1.438 |
| w28 | 38 | 0.018233 | -13.111 |
| w29 | 28 | -0.069666 | -10.224 |
| w30 | 41 | -0.013717 | 2.188 |
| w31 | 24 | 0.014874 | 19.8 |
| w32 | 30 | 0.158556 | -5.208 |

- DASHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 23 | 0.026991 | 19.359 |
| w8 | 27 | 0.086268 | 14.191 |
| w9 | 17 | 0.033369 | -9.757 |
| w10 | 33 | 0.120699 | 33.55 |
| w11 | 36 | 0.208272 | 10.064 |
| w12 | 30 | 0.068341 | -12.352 |
| w13 | 22 | 0.053658 | 32.732 |
| w14 | 33 | -0.070856 | -31.008 |
| w15 | 40 | -0.002901 | 1.26 |
| w16 | 38 | 0.225147 | 63.209 |
| w17 | 37 | 0.051182 | 17.99 |
| w18 | 32 | -0.13063 | -8.028 |
| w19 | 33 | 0.036066 | -13.225 |
| w20 | 33 | -0.04085 | -2.609 |
| w21 | 33 | -0.174272 | -35.048 |
| w22 | 37 | -0.004577 | 36.494 |
| w23 | 27 | 0.263849 | 78.449 |
| w24 | 40 | -0.03842 | -15.278 |
| w25 | 29 | 0.023428 | 29.162 |
| w26 | 28 | -0.005671 | -16.481 |
| w27 | 35 | -0.031717 | -23.859 |
| w28 | 39 | -0.112933 | -5.835 |
| w29 | 40 | -0.026405 | -16.5 |
| w30 | 34 | 0.091114 | 13.077 |
| w31 | 29 | -0.140641 | -55.44 |
| w32 | 41 | 0.033 | -25.33 |

- UNIUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 30 | -0.118895 | -20.825 |
| w19 | 34 | 0.047658 | -6.76 |
| w20 | 28 | 0.018604 | -1.327 |
| w21 | 35 | -0.071376 | -14.095 |
| w22 | 36 | 0.009658 | -13.108 |
| w23 | 33 | 0.084534 | -6.339 |
| w24 | 32 | 0.018073 | -6.899 |
| w25 | 25 | -0.016479 | 33.676 |
| w26 | 32 | 0.191623 | -14.689 |
| w27 | 33 | -0.101891 | 11.877 |
| w28 | 38 | -0.0294 | 15.695 |
| w29 | 34 | -0.085984 | 3.507 |
| w30 | 27 | 0.126503 | 2.616 |
| w31 | 26 | -0.056398 | 11.63 |
| w32 | 39 | 0.187919 | 26.641 |

- LINKUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13, w14 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 40 | -0.055703 | -27.257 |
| w16 | 33 | -0.145133 | 22.023 |
| w17 | 34 | 0.03425 | 17.505 |
| w18 | 36 | -0.09652 | 2.91 |
| w19 | 31 | 0.032241 | 1.092 |
| w20 | 27 | -0.156592 | -13.39 |
| w21 | 35 | -0.151061 | -22.397 |
| w22 | 41 | -0.118533 | -11.612 |
| w23 | 34 | 0.142429 | 36.223 |
| w24 | 26 | 0.010382 | 20.64 |
| w25 | 39 | -0.047925 | -39.857 |
| w26 | 33 | 0.056634 | -13.167 |
| w27 | 38 | -0.090172 | -28.566 |
| w28 | 37 | -0.055901 | -4.723 |
| w29 | 26 | 0.110408 | 14.793 |
| w30 | 30 | 0.029846 | 6.655 |
| w31 | 39 | -0.109299 | 10.727 |
| w32 | 29 | 0.177864 | 57.411 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 25 | 0.03181 | 16.074 |
| w23 | 41 | 0.131701 | 25.059 |
| w24 | 28 | 0.119806 | 51.798 |
| w25 | 26 | 0.14073 | 26.7 |
| w26 | 34 | 0.070324 | 2.601 |
| w27 | 43 | -0.025457 | -8.595 |
| w28 | 37 | 0.079201 | 33.77 |
| w29 | 28 | -0.089248 | -16.216 |
| w30 | 29 | 0.107533 | 44.386 |
| w31 | 21 | 0.131902 | 34.193 |
| w32 | 41 | 0.006171 | -37.7 |

- SHIBUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days); w20 (the coin's history is shorter than the plan's warm-up: 228 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 32 | 0.015333 | -10.246 |
| w22 | 24 | 0.080535 | 7.24 |
| w23 | 30 | 0.066181 | 29.515 |
| w24 | 39 | 0.03841 | 34.338 |
| w25 | 42 | -0.002685 | 234.063 |
| w26 | 30 | -0.027104 | 15.142 |
| w27 | 40 | 0.116052 | 41.979 |
| w28 | 46 | -0.09765 | -9.287 |
| w29 | 30 | -0.07507 | -25.683 |
| w30 | 37 | 0.026836 | -19.557 |
| w31 | 23 | -0.136671 | 0.765 |
| w32 | 33 | 0.063825 | -6.588 |

