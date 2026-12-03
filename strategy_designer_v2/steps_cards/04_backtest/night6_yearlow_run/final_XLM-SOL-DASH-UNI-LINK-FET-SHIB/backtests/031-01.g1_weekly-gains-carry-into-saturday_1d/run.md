# Backtest of 031-01.g1_weekly-gains-carry-into-saturday_1d

- Plan: `../../../../../03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM, SOL, DASH, UNI, LINK, FET, SHIB as XLMUSD, SOLUSD, DASHUSD, UNIUSD, LINKUSD, FETUSD, SHIBUSD; 1d bars; windows research_2016 (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (the coin's history is shorter than the plan's warm-up: 122 days asked); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 6 | 0.102889 | 3.583 |
| w9 | 6 | 0.016496 | -1.186 |
| w10 | 7 | 0.024547 | 0.065 |
| w11 | 4 | 0.015875 | -0.478 |
| w12 | 7 | -0.050839 | -4.366 |
| w13 | 11 | -0.074885 | -10.791 |
| w14 | 7 | 0.141564 | 8.071 |
| w15 | 9 | 0.108585 | 22.876 |
| w16 | 8 | 0.091237 | 6.896 |
| w17 | 7 | 0.068393 | 6.259 |
| w18 | 6 | 0.190421 | 9.663 |
| w19 | 5 | 0.129159 | 3.621 |
| w20 | 6 | -0.014137 | -2.027 |
| w21 | 7 | -0.046366 | -5.179 |
| w22 | 9 | -0.029912 | -2.253 |
| w23 | 6 | -0.065502 | -7.995 |
| w24 | 7 | 0.12006 | 4.299 |
| w25 | 6 | 0.136583 | 10.964 |
| w26 | 6 | 0.274154 | 18.658 |
| w27 | 7 | 0.50759 | 99.502 |
| w28 | 7 | 0.056993 | 1.937 |
| w29 | 4 | 0.215949 | 17.472 |
| w30 | 3 | -0.041066 | -4.176 |
| w31 | 6 | 0.002999 | -3.143 |
| w32 | 5 | -0.161789 | -13.188 |

- SOLUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 7 | 0.057311 | 2.267 |
| w20 | 5 | 0.047888 | 1.189 |
| w21 | 8 | 0.066886 | 3.954 |
| w22 | 7 | 0.164279 | 16.698 |
| w23 | 6 | 0.010279 | -0.482 |
| w24 | 11 | 0.115454 | 26.119 |
| w25 | 8 | -0.003167 | -0.32 |
| w26 | 7 | 0.073074 | 5.69 |
| w27 | 8 | 0.006357 | 1.636 |
| w28 | 7 | 0.260564 | 24.641 |
| w29 | 8 | 0.086511 | 7.804 |
| w30 | 5 | -0.023182 | -2.238 |
| w31 | 7 | -0.037638 | -4.049 |
| w32 | 4 | 0.019098 | 2.183 |

- DASHUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 8 | 0.084903 | 12.294 |
| w7 | 5 | 0.018111 | -1.78 |
| w8 | 3 | 0.111347 | 1.424 |
| w9 | 2 | 0.048601 | 1.012 |
| w10 | 8 | 0.06133 | 3.902 |
| w11 | 5 | 0.06783 | 2.195 |
| w12 | 4 | -0.100652 | -9.635 |
| w13 | 10 | -0.051756 | -0.463 |
| w14 | 7 | 0.27396 | 27.846 |
| w15 | 8 | 0.167733 | 16.889 |
| w16 | 9 | 0.191872 | 22.559 |
| w17 | 9 | -0.027751 | -4.356 |
| w18 | 7 | 0.072055 | 2.907 |
| w19 | 5 | 0.089686 | 2.284 |
| w20 | 5 | 0.05904 | 1.198 |
| w21 | 11 | 0.028121 | 0.614 |
| w22 | 7 | -0.107287 | -8.54 |
| w23 | 5 | 0.053102 | 0.399 |
| w24 | 9 | 0.11946 | 10.207 |
| w25 | 6 | 0.258195 | 21.227 |
| w26 | 9 | 0.106921 | 4.018 |
| w27 | 11 | 0.202752 | 34.354 |
| w28 | 7 | -0.073775 | -2.337 |
| w29 | 6 | 0.064712 | 3.673 |
| w30 | 4 | 0.094194 | 8.108 |
| w31 | 4 | -0.097255 | -5.288 |
| w32 | 5 | 0.045951 | 4.839 |

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | -0.02234 | -0.289 |
| w18 | 6 | 0.036027 | 0.865 |
| w19 | 3 | 0.040251 | 0.488 |
| w20 | 8 | 0.057533 | 3.12 |
| w21 | 7 | -0.050451 | -3.954 |
| w22 | 9 | 0.127214 | 9.618 |
| w23 | 7 | -0.099055 | -10.284 |
| w24 | 8 | 0.025486 | 4.983 |
| w25 | 8 | 0.007251 | 1.575 |
| w26 | 7 | 0.141122 | 8.956 |
| w27 | 9 | 0.079083 | 12.619 |
| w28 | 7 | -0.028256 | -3.38 |
| w29 | 7 | 0.05606 | 7.961 |
| w30 | 3 | 0.014793 | -0.599 |
| w31 | 4 | -0.033289 | -3.318 |
| w32 | 7 | -0.017412 | 0.172 |

- LINKUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days); w13 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w14 | 12 | 0.142166 | 15.735 |
| w15 | 6 | 0.108755 | 5.313 |
| w16 | 11 | -0.052823 | -3.173 |
| w17 | 8 | -0.055707 | -4.649 |
| w18 | 8 | 0.034954 | 1.049 |
| w19 | 4 | -0.006697 | -1.339 |
| w20 | 9 | -0.034683 | -2.376 |
| w21 | 7 | 0.008298 | -1.037 |
| w22 | 9 | 0.050363 | 5.05 |
| w23 | 7 | -0.041758 | -3.502 |
| w24 | 11 | 0.083667 | 15.867 |
| w25 | 6 | 0.033154 | 1.72 |
| w26 | 8 | 0.056972 | 2.744 |
| w27 | 10 | -0.011994 | 2.232 |
| w28 | 7 | -0.010808 | -0.915 |
| w29 | 6 | 0.176954 | 21.113 |
| w30 | 5 | 0.006831 | -0.646 |
| w31 | 9 | -0.046239 | -4.905 |
| w32 | 5 | 0.044734 | 6.062 |

- FETUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days); w21 (the coin's history is shorter than the plan's warm-up: 122 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 9 | 0.027389 | 5.216 |
| w23 | 7 | -0.095822 | -8.026 |
| w24 | 11 | 0.083758 | 16.589 |
| w25 | 9 | 0.13081 | 19.179 |
| w26 | 6 | 0.002344 | -1.326 |
| w27 | 8 | 0.102866 | 8.621 |
| w28 | 7 | 0.089768 | 4.183 |
| w29 | 6 | 0.154305 | 8.257 |
| w30 | 5 | -0.054951 | -3.935 |
| w31 | 6 | 0.011862 | -1.035 |
| w32 | 5 | 0.107469 | 7.381 |

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 5 | 0.107037 | 4.137 |
| w21 | 7 | 0.194249 | 10.358 |
| w22 | 9 | 0.089442 | 5.943 |
| w23 | 6 | 0.157897 | 9.163 |
| w24 | 7 | 0.100699 | 11.523 |
| w25 | 6 | 0.179002 | 21.825 |
| w26 | 6 | 0.075246 | 2.143 |
| w27 | 7 | 0.040176 | 3.67 |
| w28 | 8 | -0.036738 | -4.77 |
| w29 | 6 | 0.220621 | 16.614 |
| w30 | 5 | 0.022491 | -0.87 |
| w31 | 7 | -0.03655 | -7.093 |
| w32 | 6 | -0.087102 | -4.826 |

