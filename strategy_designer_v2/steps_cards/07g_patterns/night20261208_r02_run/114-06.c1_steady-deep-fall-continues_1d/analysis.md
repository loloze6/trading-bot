---
line: 7.g patterns
backtest: 114-06.c1_steady-deep-fall-continues_1d
idea tested: 114-06.c1_steady-deep-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4788 USD
---
## Findings
- **F1:** Across all coins, the test idea's smoothness grade adds nothing on falls. Over 28 days after a 28-day fall, the regression of excess return on depth and loss-share gives t 0.77 for depth and t 0.62 for smoothness (155 cases, 40 days). Over 14 days it gives t 1.33 and t 0.86 (303 cases, 84 days). The loss-share terciles of falls all trail the coin's drift by a similar amount: -7.12 %, -9.87 % and -4.72 %, with t -1.51, -1.69 and -0.52.
- **F2:** Rises show no smoothness grade either. Over the next 28 days, the gain-share terciles of 28-day rises read +13.15 % (t 1.25), -3.17 % (t -0.67) and +12.47 % (t 0.85), with no order. By path efficiency quartile, rises read +12.36 %, +3.39 %, +12.14 % and +3.46 %, all with t under 1.
- **F3:** The only steady shortfall sits in the falling calm regime, and it does not grade with the fall. In falling calm, excess return runs -3.42 % over 7 days (t -2.03, 212 cases), -6.89 % over 14 days (t -1.92) and -15.83 % over 28 days (t -2.24, 49 cases, 19 days). Inside it, the 28-day fall's depth has the wrong sign (slope -0.318, t -1.59 at 28 days), and the shortfall is largest in the top 28-day-return tercile (-30.73 %, t -2.02, 11 cases). That is a relief rally fading in a calm downtrend, which the map already holds as falling calm short (070-01.b1.b1.b1, 074-01.b1.g2).
- **F4:** In falling agitated, the same 14-day excess turns positive at +4.34 % (39 cases) against -6.89 % in falling calm. The book's short positions there lost -15.36 bps a coin-day (t -3.39, 710 coin-days). This is the rebound the map already holds as falling agitated long (five strategies).
- **F5:** The book lost in every regime. The largest losses were rising calm at -22.53 bps a coin-day (t -3.41) and choppy agitated at -21.25 bps (t -1.73). By year it was positive only in 2018 (+12.7 bps a day, while holding lost -35.2 bps) and negative in 2016, 2017, 2019, 2020 and 2021. It is a short book paying the market's drift, which matches the -5.16 % normal drift against the cases.
- **F6:** Other angles showed nothing that stands out from chance after this many looks. By 28-day volatility quartile, 28-day excess ranges from -5.71 % to +3.43 % with every |t| under 1. By last-day and 7-day return quintile, the largest 7-day |t| is 1.99. The few cells with |t| above 3 (choppy calm middle tercile, -16.75 %, 7 cases; rising-unknown bottom tercile, 11 cases) rest on fewer than 12 cases among about 60 cells.

## Ideas
- No ideas: The smoothness effect the brief claims is not in these bars in either direction (F1, F2), and the only patterns that stand out (the falling calm relief fade, the falling agitated rebound) are already held on the regime map (F3, F4). The rest, across volatility, recent-return, regime-by-depth and yearly angles, cannot be told from chance (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
