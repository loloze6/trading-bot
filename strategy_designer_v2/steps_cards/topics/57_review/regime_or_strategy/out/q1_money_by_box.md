# Q1: where the money is lost and could be earned (diagnose.py)

## v6: points and book-coin-days by box

| group | weak windows, points | weak windows, coin_days | falling-market windows, points | falling-market windows, coin_days | rising-market windows, points | rising-market windows, coin_days |
|---|---|---|---|---|---|---|
| no position at the close | -2.03 | 70299 | -5.60 | 169463 | -5.20 | 114157 |
| rising agitated long | -3.54 | 2078 | -3.34 | 4216 | +34.63 | 6702 |
| choppy calm long | -1.80 | 2142 | -1.76 | 3354 | +14.53 | 5055 |
| rising calm long | -0.66 | 1616 | -1.71 | 2080 | +31.45 | 5225 |
| falling calm long | +0.95 | 2345 | -0.50 | 7769 | +23.91 | 3354 |
| falling agitated short | +0.61 | 1176 | +0.18 | 2926 | -0.06 | 470 |
| rising calm short | -0.01 | 677 | +0.59 | 996 | -6.37 | 1281 |
| falling agitated long | +0.36 | 1976 | +1.99 | 5533 | +4.12 | 1902 |
| choppy agitated short | +1.64 | 612 | +2.30 | 1484 | -3.11 | 481 |
| choppy agitated long | -0.19 | 1272 | +3.09 | 2848 | +17.20 | 1867 |
| choppy calm short | +0.59 | 1182 | +3.20 | 2069 | -3.40 | 1574 |
| rising agitated short | +0.66 | 720 | +3.23 | 1376 | -4.97 | 1088 |
| no box | -2.63 | 25433 | +13.52 | 74434 | +56.50 | 54556 |
| falling calm short | +0.35 | 1716 | +22.97 | 6192 | -8.10 | 1843 |

### v6: holding's money by the coin's label at the previous close, weak windows (a full long / short on every portfolio coin-day; points of the portfolio)

| label | coin_days | mean daily return, % | long_points | short_points | share_of_days |
|---|---|---|---|---|---|
| rising agitated | 1187 | -0.30 | -14.79 | +14.79 | 11 % |
| unknown | 2767 | -0.07 | -7.48 | +7.48 | 25 % |
| falling calm | 2515 | -0.09 | -6.84 | +6.84 | 23 % |
| rising calm | 1218 | -0.10 | -5.88 | +5.88 | 11 % |
| choppy calm | 1413 | -0.08 | -5.14 | +5.14 | 13 % |
| choppy agitated | 667 | -0.15 | -4.08 | +4.08 | 6 % |
| falling agitated | 1340 | -0.05 | -2.89 | +2.89 | 12 % |

### v6: holding's money by the coin's label at the previous close, falling-market windows (a full long / short on every portfolio coin-day; points of the portfolio)

| label | coin_days | mean daily return, % | long_points | short_points | share_of_days |
|---|---|---|---|---|---|
| falling calm | 7883 | -0.28 | -149.20 | +149.20 | 27 % |
| unknown | 8596 | -0.14 | -93.26 | +93.26 | 30 % |
| rising agitated | 2334 | -0.43 | -63.88 | +63.88 | 8 % |
| choppy calm | 2528 | -0.28 | -47.40 | +47.40 | 9 % |
| rising calm | 1781 | -0.16 | -14.68 | +14.68 | 6 % |
| choppy agitated | 1791 | -0.15 | -12.04 | +12.04 | 6 % |
| falling agitated | 3936 | +0.10 | +25.72 | -25.72 | 14 % |

## one generation (no rule 3, shared days 0.6): points and book-coin-days by box

| group | weak windows, points | weak windows, coin_days | falling-market windows, points | falling-market windows, coin_days | rising-market windows, points | rising-market windows, coin_days |
|---|---|---|---|---|---|---|
| no position at the close | -3.56 | 175880 | -5.94 | 280822 | -0.39 | 185311 |
| choppy calm long | -1.75 | 4279 | -2.37 | 5279 | +18.38 | 8922 |
| rising calm long | -0.97 | 2502 | -2.02 | 3371 | +31.63 | 7719 |
| falling calm long | -0.49 | 6343 | -1.83 | 9082 | +18.27 | 5075 |
| rising agitated long | -1.56 | 2331 | -1.26 | 4267 | +26.44 | 8428 |
| falling agitated short | +0.05 | 1510 | -0.11 | 2723 | -0.35 | 443 |
| rising calm short | +0.08 | 710 | +0.33 | 1002 | -3.28 | 1305 |
| choppy agitated short | +0.59 | 729 | +1.26 | 1396 | -1.59 | 460 |
| rising agitated short | +0.39 | 800 | +1.42 | 1360 | -2.77 | 1096 |
| choppy calm short | +1.37 | 2087 | +2.57 | 3170 | -1.70 | 2026 |
| choppy agitated long | +0.37 | 1314 | +2.65 | 2716 | +11.38 | 2487 |
| falling agitated long | -0.37 | 3147 | +2.87 | 6455 | +3.30 | 2594 |
| no box | -2.95 | 63293 | +7.63 | 114579 | +52.58 | 90585 |
| falling calm short | +2.45 | 4088 | +12.51 | 6182 | -4.33 | 1865 |

### one generation (no rule 3, shared days 0.6): holding's money by the coin's label at the previous close, weak windows (a full long / short on every portfolio coin-day; points of the portfolio)

| label | coin_days | mean daily return, % | long_points | short_points | share_of_days |
|---|---|---|---|---|---|
| falling calm | 5606 | -0.14 | -39.60 | +39.60 | 32 % |
| rising agitated | 1306 | -0.38 | -22.35 | +22.35 | 7 % |
| choppy calm | 1777 | -0.14 | -15.50 | +15.50 | 10 % |
| unknown | 4601 | -0.09 | -13.45 | +13.45 | 26 % |
| rising calm | 1273 | -0.10 | -6.20 | +6.20 | 7 % |
| choppy agitated | 867 | -0.14 | -5.09 | +5.09 | 5 % |
| falling agitated | 2040 | +0.02 | +1.03 | -1.03 | 12 % |

### one generation (no rule 3, shared days 0.6): holding's money by the coin's label at the previous close, falling-market windows (a full long / short on every portfolio coin-day; points of the portfolio)

| label | coin_days | mean daily return, % | long_points | short_points | share_of_days |
|---|---|---|---|---|---|
| falling calm | 7883 | -0.28 | -149.20 | +149.20 | 27 % |
| unknown | 8596 | -0.14 | -93.26 | +93.26 | 30 % |
| rising agitated | 2334 | -0.43 | -63.88 | +63.88 | 8 % |
| choppy calm | 2528 | -0.28 | -47.40 | +47.40 | 9 % |
| rising calm | 1781 | -0.16 | -14.68 | +14.68 | 6 % |
| choppy agitated | 1791 | -0.15 | -12.04 | +12.04 | 6 % |
| falling agitated | 3936 | +0.10 | +25.72 | -25.72 | 14 % |
