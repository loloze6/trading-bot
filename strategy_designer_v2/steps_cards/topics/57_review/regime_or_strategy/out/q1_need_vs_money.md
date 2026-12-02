# Q1, second reading: the need by days against the money by box and side (extra.py)

## v6

The rule's table (need = the market's share of the regime on the weak windows; supply = strategies naming the regime exactly, on the side; score = need / (1 + supply)), top 6:

| regime | side | share | named_exactly | score |
|---|---|---|---|---|
| falling calm | long | +0.28 | 0 | +0.28 |
| choppy calm | long | +0.17 | 0 | +0.17 |
| choppy calm | short | +0.17 | 0 | +0.17 |
| rising agitated | short | +0.15 | 0 | +0.15 |
| rising agitated | long | +0.15 | 0 | +0.15 |
| falling calm | short | +0.28 | 1 | +0.14 |

### weak windows: the money by box and side, beside the need by days

| box | need by days (share) | money there (a full position, points) | of it, label right | of it, label wrong | the portfolio took | its coin-days |
|---|---|---|---|---|---|---|
| rising agitated short | 11 % | +14.79 | +0.09 | +14.70 | +0.66 | 720 |
| falling calm short | 23 % | +6.84 | +33.21 | -26.37 | +0.35 | 1716 |
| rising calm short | 11 % | +5.88 | -13.60 | +19.48 | -0.01 | 677 |
| choppy calm short | 13 % | +5.14 | +2.85 | +2.29 | +0.59 | 1182 |
| choppy agitated short | 6 % | +4.08 | -1.87 | +5.96 | +1.64 | 612 |
| falling agitated short | 12 % | +2.89 | +14.43 | -11.54 | +0.61 | 1176 |
| falling agitated long | 12 % | -2.89 | -14.43 | +11.54 | +0.36 | 1976 |
| choppy agitated long | 6 % | -4.08 | +1.87 | -5.96 | -0.19 | 1272 |
| choppy calm long | 13 % | -5.14 | -2.85 | -2.29 | -1.80 | 2142 |
| rising calm long | 11 % | -5.88 | +13.60 | -19.48 | -0.66 | 1616 |
| falling calm long | 23 % | -6.84 | -33.21 | +26.37 | +0.95 | 2345 |
| rising agitated long | 11 % | -14.79 | -0.09 | -14.70 | -3.54 | 2078 |

### falling-market windows: the money by box and side, beside the need by days

| box | need by days (share) | money there (a full position, points) | of it, label right | of it, label wrong | the portfolio took | its coin-days |
|---|---|---|---|---|---|---|
| falling calm short | 27 % | +149.20 | +207.86 | -58.66 | +22.97 | 6192 |
| rising agitated short | 8 % | +63.88 | -5.63 | +69.51 | +3.23 | 1376 |
| choppy calm short | 9 % | +47.40 | +0.34 | +47.06 | +3.20 | 2069 |
| falling agitated long | 14 % | +25.72 | -9.07 | +34.79 | +1.99 | 5533 |
| rising calm short | 6 % | +14.68 | -20.96 | +35.63 | +0.59 | 996 |
| choppy agitated short | 6 % | +12.04 | -7.75 | +19.78 | +2.30 | 1484 |
| choppy agitated long | 6 % | -12.04 | +7.75 | -19.78 | +3.09 | 2848 |
| rising calm long | 6 % | -14.68 | +20.96 | -35.63 | -1.71 | 2080 |
| falling agitated short | 14 % | -25.72 | +9.07 | -34.79 | +0.18 | 2926 |
| choppy calm long | 9 % | -47.40 | -0.34 | -47.06 | -1.76 | 3354 |
| rising agitated long | 8 % | -63.88 | +5.63 | -69.51 | -3.34 | 4216 |
| falling calm long | 27 % | -149.20 | -207.86 | +58.66 | -0.50 | 7769 |

(one generation: the need read on 122 candidates' common records)

## one generation (no rule 3, shared days 0.6)

The rule's table (need = the market's share of the regime on the weak windows; supply = strategies naming the regime exactly, on the side; score = need / (1 + supply)), top 6:

| regime | side | share | named_exactly | score |
|---|---|---|---|---|
| falling calm | long | +0.41 | 0 | +0.41 |
| falling calm | short | +0.41 | 1 | +0.20 |
| choppy calm | long | +0.15 | 0 | +0.15 |
| choppy calm | short | +0.15 | 0 | +0.15 |
| rising agitated | short | +0.11 | 0 | +0.11 |
| rising agitated | long | +0.11 | 0 | +0.11 |

### weak windows: the money by box and side, beside the need by days

| box | need by days (share) | money there (a full position, points) | of it, label right | of it, label wrong | the portfolio took | its coin-days |
|---|---|---|---|---|---|---|
| falling calm short | 32 % | +39.60 | +83.32 | -43.72 | +2.45 | 4088 |
| rising agitated short | 7 % | +22.35 | -1.49 | +23.84 | +0.39 | 800 |
| choppy calm short | 10 % | +15.50 | +3.56 | +11.93 | +1.37 | 2087 |
| rising calm short | 7 % | +6.20 | -14.24 | +20.45 | +0.08 | 710 |
| choppy agitated short | 5 % | +5.09 | -1.88 | +6.97 | +0.59 | 729 |
| falling agitated long | 12 % | +1.03 | -14.19 | +15.22 | -0.37 | 3147 |
| falling agitated short | 12 % | -1.03 | +14.19 | -15.22 | +0.05 | 1510 |
| choppy agitated long | 5 % | -5.09 | +1.88 | -6.97 | +0.37 | 1314 |
| rising calm long | 7 % | -6.20 | +14.24 | -20.45 | -0.97 | 2502 |
| choppy calm long | 10 % | -15.50 | -3.56 | -11.93 | -1.75 | 4279 |
| rising agitated long | 7 % | -22.35 | +1.49 | -23.84 | -1.56 | 2331 |
| falling calm long | 32 % | -39.60 | -83.32 | +43.72 | -0.49 | 6343 |

### falling-market windows: the money by box and side, beside the need by days

| box | need by days (share) | money there (a full position, points) | of it, label right | of it, label wrong | the portfolio took | its coin-days |
|---|---|---|---|---|---|---|
| falling calm short | 27 % | +149.20 | +207.86 | -58.66 | +12.51 | 6182 |
| rising agitated short | 8 % | +63.88 | -5.63 | +69.51 | +1.42 | 1360 |
| choppy calm short | 9 % | +47.40 | +0.34 | +47.06 | +2.57 | 3170 |
| falling agitated long | 14 % | +25.72 | -9.07 | +34.79 | +2.87 | 6455 |
| rising calm short | 6 % | +14.68 | -20.96 | +35.63 | +0.33 | 1002 |
| choppy agitated short | 6 % | +12.04 | -7.75 | +19.78 | +1.26 | 1396 |
| choppy agitated long | 6 % | -12.04 | +7.75 | -19.78 | +2.65 | 2716 |
| rising calm long | 6 % | -14.68 | +20.96 | -35.63 | -2.02 | 3371 |
| falling agitated short | 14 % | -25.72 | +9.07 | -34.79 | -0.11 | 2723 |
| choppy calm long | 9 % | -47.40 | -0.34 | -47.06 | -2.37 | 5279 |
| rising agitated long | 8 % | -63.88 | +5.63 | -69.51 | -1.26 | 4267 |
| falling calm long | 27 % | -149.20 | -207.86 | +58.66 | -1.83 | 9082 |
