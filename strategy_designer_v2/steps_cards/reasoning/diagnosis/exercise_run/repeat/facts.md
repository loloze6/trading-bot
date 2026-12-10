# The diagnosis set's facts

Portfolio: two versions of the same research. **v21** (17 strategies) for the
tables by window, strategy and source; **live** (`v8_24coins`, 15 strategies, 24 coins, 2016-01-02 to 2026-08-31,
3,864 days, after measured costs) for the year, regime, falls and coin tables. A window is one of 32 four-month test
windows (w1 = 2016-01 ... w32 = 2026-05); "before" = w1-w18 (before 2022-01-01), "from 2022" = w19-w32. A window's
market is **up** when holding the portfolio's coins (equal weight) returned more than 0 in it, **down** otherwise.
Bps = 0.01 % a day. Counts are given in brackets.

## by_year
*When: the portfolio's result each year, against holding the same coins.* (live; sum of daily returns)
| Year | Portfolio | Holding | Market trend: share of days rising / choppy / falling |
|---|---|---|---|
| 2016 | +40.2 % | +145.3 % | 87 / 11 / 3 % |
| 2017 | +93.3 % | +507.8 % | 97 / 3 / 0 % |
| 2018 | +21.0 % | +216.7 % | 47 / 5 / 48 % |
| 2019 | +27.5 % | +31.6 % | 32 / 10 / 58 % |
| 2020 | +74.8 % | +157.3 % | 66 / 23 / 12 % |
| 2021 | +52.3 % | +232.1 % | 76 / 21 / 3 % |
| 2022 | +3.1 % | -116.9 % | 0 / 13 / 87 % |
| 2023 | +50.3 % | +116.6 % | 44 / 38 / 17 % |
| 2024 | +60.3 % | +80.1 % | 54 / 11 / 35 % |
| 2025 | +0.5 % | -44.1 % | 35 / 25 / 40 % |
| 2026 (to 08-31) | +0.1 % | -17.9 % | 0 / 5 / 95 % |

## market_period_portfolio
*When: the portfolio's result in windows where the market rose or fell, before and from 2022, against holding.* (v21)
| Market in the window | Period | Windows | Portfolio, mean a window | Portfolio Sharpe | Holding, mean a window | Windows the portfolio lost |
|---|---|---|---|---|---|---|
| up | before | 12 | +12.8 % | 3.2 | +160.2 % | 0 |
| up | from 2022 | 6 | +8.5 % | 2.2 | +48.7 % | 0 |
| down | before | 6 | +2.8 % | 0.9 | -32.0 % | 2 |
| down | from 2022 | 8 | -0.3 % | -0.1 | -28.8 % | 6 |
Share of windows that are down: before 6 of 18 (33 %), from 2022 8 of 14 (57 %).

## market_period_strategies
*In whom: each strategy's Sharpe in up and down windows, before against from 2022; how many weaken (sign test across
strategies).* (v21; each strategy's whole common record, its daily return the mean over its coins)
| Market | Lower from 2022 | Higher | Sign test, two-sided p | Median change of Sharpe | Lower / higher by more than 0.3 |
|---|---|---|---|---|---|
| up | 11 | 6 | 0.33 | -0.27 | 8 / 4 |
| down | 16 | 1 | 0.0003 | -0.45 | 11 / 1 |

| Strategy | Source of return | Up: before → from 2022 | Down: before → from 2022 | Mean per down window, %: before → from 2022 | Days in a position (of 3,864) |
|---|---|---|---|---|---|
| 077-01 | none named | 0.91 → 1.22 | 1.57 → -0.14 | +1.8 → -0.1 | 333 |
| 074-01 | trend | 0.05 → -2.00 | 1.56 → 0.28 | +5.8 → +0.7 | 817 |
| 026-04 | trend + seasonality | 0.35 → -0.10 | 0.29 → 0.75 | +0.2 → +1.8 | 190 |
| 031-01 (volatile down day) | reversal | 0.94 → 0.57 | 0.78 → 0.55 | +2.6 → +1.5 | 1,197 |
| 030-03 | reversal | 0.99 → 0.92 | 1.04 → 0.52 | +2.5 → +1.3 | 1,362 |
| 103-02 | none named | 0.50 → 2.13 | -0.20 → -0.65 | -0.6 → -1.4 | 1,114 |
| 092-01 | trend | 2.08 → 1.89 | 0.13 → 0.13 | +0.4 → +0.3 | 2,937 |
| 028-04 | reversal | 1.91 → 0.20 | -0.45 → -1.71 | -2.5 → -7.4 | 2,346 |
| 031-01 (thursday) | trend + seasonality | 1.54 → 1.82 | 0.94 → 0.11 | +3.1 → +0.4 | 932 |
| 031-01 (weekly gains) | trend + seasonality | 1.02 → 1.16 | -0.04 → -0.08 | -0.1 → -0.1 | 468 |
| 032-01 | trend | 1.87 → 0.10 | 0.72 → 0.46 | +5.7 → +3.0 | 3,772 |
| 001-01 | trend | 2.82 → 2.36 | -0.39 → -1.37 | -2.4 → -5.1 | 3,316 |
| 018-05 | trend + reversal | 2.53 → 2.26 | -0.46 → -1.07 | -3.6 → -7.7 | 3,231 |
| 067-02 | trend | 0.55 → 1.31 | 0.21 → 0.17 | +0.6 → +0.3 | 1,727 |
| 011-01 (weekend reversal) | reversal + seasonality | -0.00 → 1.05 | 1.17 → 0.20 | +4.1 → +0.6 | 903 |
| 011-01 (turbulent weekend) | reversal + seasonality | 1.44 → 0.82 | 0.65 → 0.33 | +2.4 → +0.8 | 581 |
| 026-03 | trend + seasonality | 1.59 → 0.34 | 0.66 → 0.21 | +1.7 → +0.5 | 810 |
By kind (a strategy with two sources counts in both): lower from 2022 in up / down windows: trend 7 / 9 of 10,
reversal 5 / 6 of 6, seasonality 3 / 5 of 6.
Down windows before 2022: w7-w9 (2018, one fall of -38 % to -54 % a window), w12, w17, w18; from 2022: w19-w21 (2022)
and five others (w23, w26, w28, w30, w31).

## market_period_strategies_old_coins
*The same on the coins that traded before 2022 only (17 coins in all, 9 to 17 per strategy; most start in 2020-21).*
| Market | Lower from 2022 | Higher | Sign test p | Median change of Sharpe | Lower / higher by more than 0.3 | Coin-days before / from 2022 |
|---|---|---|---|---|---|---|
| down | 14 | 3 | 0.013 | -0.29 | 8 / 1 | 112,495 / 237,735 |
| up | 11 | 6 | 0.33 | -0.39 | 11 / 3 | 152,164 / 180,025 |
From 2022, the newer coins (first data from 2022) against the old coins, same windows: down windows, newer below old for
13 of 17 (median Sharpe -0.23 against 0.18; coin-days 97,239 / 237,735); up windows, newer below old for 6 of 17
(median 1.19 against 0.84).

## market_regime
*Where: the portfolio's result by the market's regime at the previous close (the standard regime rule on the coins'
equal-weight index), before and from 2022, against holding.* (live; bps a day)
| Market trend | Period | Days | Portfolio | Holding | Portfolio Sharpe |
|---|---|---|---|---|---|
| rising | before | 1,465 | +16.1 | +78.9 | 2.90 |
| rising | from 2022 | 482 | +3.8 | -5.8 | 0.79 |
| choppy | before | 264 | +11.4 | +28.3 | 2.13 |
| choppy | from 2022 | 327 | +18.9 | +15.0 | 2.70 |
| falling | before | 445 | +9.7 | +13.6 | 2.46 |
| falling | from 2022 | 881 | +3.9 | -0.4 | 1.25 |

All years, by the full market regime:
| Market regime | Days (share) | Portfolio | Holding |
|---|---|---|---|
| rising agitated | 872 (23 %) | +14.8 | +94.5 |
| rising calm | 732 (19 %) | +11.4 | +23.1 |
| choppy agitated | 180 (5 %) | +9.3 | +22.4 |
| choppy calm | 320 (8 %) | +11.9 | +15.8 |
| falling agitated | 309 (8 %) | +5.6 | +30.8 |
| falling calm | 690 (18 %) | +5.4 | -5.1 |
| unknown | 761 (20 %) | +13.3 | +21.6 |
From 2022, in a rising market: rising calm -2.8, rising agitated -2.1 (portfolio, bps a day).

## coin_regime
*Where: the portfolio's result by the coin's own regime at the previous close and the side held, in the portfolio's 8
weak windows (windows with a loss: w12, w18, w19, w21, w23, w28, w30, w31) against the 24 others.* (v21; points of
return; in brackets: strategies, share of coin-days)
| Coin regime, side | Weak windows | Other windows |
|---|---|---|
| rising calm long | -2.3 (13; 2 %) | +38.6 (14; 6 %) |
| rising agitated long | -1.8 (12; 2 %) | +32.2 (12; 10 %) |
| choppy calm long | -5.1 (14; 4 %) | +28.6 (14; 7 %) |
| choppy agitated long | -0.6 (13; 1 %) | +19.0 (13; 4 %) |
| falling calm long | -2.4 (14; 8 %) | +23.4 (14; 8 %) |
| falling agitated long | -0.1 (12; 2 %) | +5.9 (12; 4 %) |
| shorts, all regimes | +0.3 to +3.5 each | -1.4 to +7.6 each |
| regime not ready | -1.3 (13; 4 %) | +35.9 (13; 10 %) |
| regime unknown | -0.6 (17; 8 %) | +37.0 (17; 19 %) |
Holding the coins in the weak windows, by coin regime (bps a day): rising agitated -38.8, choppy agitated -35.2, choppy
calm -26.3, falling calm -19.1, rising calm -15.1, falling agitated -0.9. 41 % of the coin-days have no regime (27 %
unknown, 14 % not ready).

## falls_by_strategy
*In whom: each strategy's share of the losses in the deepest falls, beside its share of the positions.* (live)
| Episode | Days | Fall | Market move | Coins | Strategies that lost | Top 4 losers: share of losses / of positions |
|---|---|---|---|---|---|---|
| fall 1: 2025-07-23 to 2026-05-17 | 299 | 17.2 % | -60 % | 24 | 12 of 15 | 73 % / 38 % |
| fall 2: 2022-11-06 to 11-09 | 4 | 13.4 % | -35 % | 23 | 11 | 70 % / 71 % |
| fall 3: 2017-01-05 to 01-11 | 7 | 12.5 % | -19 % | 3 | 10 | 63 % / 45 % |
| fall 4: 2016-06-17 to 06-22 | 6 | 12.5 % | -26 % | 3 | 8 | 77 % / 68 % |
| fall 5: 2017-03-17 to 03-18 | 2 | 12.3 % | -10 % | 3 | 9 | 63 % / 57 % |
| the 8 down windows from 2022 | 120 each | +7.5 % to -8.9 % | -14 % to -46 % | 20-24 | 5 to 11 | 69-98 % / 31-58 % |
In the top 4 losers, of 13 episodes (5 falls, 8 down windows): 001-01 (high RSI, trend continues, long) 13; 018-05
(hourly plunge in an uptrend rebounds, long) 12; 031-01 thursday (Thursday rise into the weekend) 8. Across the 13,
001-01 and 018-05 each lose about twice their share of the positions.
Fall 1: 001-01 26 % of the losses on 12 % of the positions; 018-05 24 % on 15 %; 031-01 thursday 14 % on 4 %; 032-01
6 % on 31 %; 030-03 gained.
Side: the losses are long, 98-100 % in falls 2-5 (on 89-100 % long positions), 72 % in fall 1 (on 69 %); 78 % of all
positions are long.
By the market regime of the fall's days: fall 1 falling calm 38 %, unknown 34 %, rising calm 24 %; falls 2 and 3
choppy calm 100 %; fall 4 rising calm 100 %; fall 5 rising agitated 100 %. All 5 falls: 62 % of their days in a
falling market, against 34 % of all days. By the coin regime, share of losses / of positions, fall 1: falling calm
31/33, choppy calm 26/22, unknown 21/20, rising calm 13/15; fall 2: choppy calm 41/36, falling calm 34/42.
By the size of the forecast: the share of losses follows the share of positions in every fall but fall 3 (57/38 at the
largest bin).

## falls_by_coin
*Where: each coin's share of the losses in the deepest falls, beside its share of the positions.* (live)
| Episode | Top 6 coins (of 24): share of losses / of positions |
|---|---|
| fall 1 | 50 % / 23 % |
| fall 2 | 51 % / 36 % |
| the 8 down windows from 2022 | 57-100 %, a different set of coins in each window |

## by_coin
*Where: the portfolio's result on each coin, before and from 2022, against holding it.*
Not measured on 2026-12-09 (no table).

## by_source_of_return
*In whom: the result by source of return, before and from 2022.* (v21; points of return summed over the windows; in
brackets: strategies)
| Source of return | Before (w1-18) | From 2022 (w19-32) | All |
|---|---|---|---|
| trend (5) | +83.7 | +19.9 | +103.7 |
| trend + reversal (1) | +25.4 | +6.7 | +32.1 |
| trend + seasonality (4) | +21.1 | +12.1 | +33.1 |
| reversal (3) | +20.5 | +1.1 | +21.6 |
| reversal + seasonality (2) | +6.7 | +3.8 | +10.5 |
| none named (2) | +5.5 | +3.8 | +9.2 |
| all (17) | +162.9 | +47.4 | +210.2 |
Every strategy reads its own coin's past only (17 of 17); information: price 9, price + calendar 5, price + volume 2,
price + volume + calendar 1. Sources never held: carry, value, volatility, flow, relative value, event.

## trades_vs_random_best_gain
*How: the trades' best close reached, by window market and period, against a random entry (same coin, side, window and
bars held, entered at a random bar, fixed seed).* (v21's 17 strategies, 64,256 trades: 53,964 long, 10,292 short)
| Long trades | Trades | Best close reached, mean %: strategy / random | Realised, mean %: strategy / random |
|---|---|---|---|
| down windows, before | 6,857 | 2.81 / 2.24 | +0.26 / -0.16 |
| down windows, from 2022 | 15,978 | 1.62 / 1.72 | -0.64 / -0.28 |
| up windows, before | 13,238 | 4.29 / 3.58 | +2.04 / +1.54 |
| up windows, from 2022 | 17,891 | 3.86 / 3.33 | +1.34 / +1.18 |

Per strategy-side (at least 30 trades in the group):
| Group | Strategy-sides | Best close above random | Median excess, points | Realised above random |
|---|---|---|---|---|
| down windows, before | 21 | 16 | +1.03 | 16 |
| down windows, from 2022 | 21 | 10 | -0.04 | 8 |
| up windows, before | 19 | 12 | +0.33 | 15 |
| up windows, from 2022 | 21 | 14 | +0.34 | 12 |
By source, long, down windows, all years (best close / realised, strategy against random): trend 2.88 / 2.91 and
-0.75 / -0.34; reversal 2.08 / 2.06 and -0.18 / -0.20; seasonality 0.80 / 0.38 and +0.24 / -0.23.

## trades_vs_random_kept
*How: the share of that move kept at the exit, by window market and period, against a random entry.*
| Long trades | Sum of realised over sum of best close: strategy | Random |
|---|---|---|
| all windows, before | 23 % | n/a |
| all windows, from 2022 | 8 % | n/a |
| down windows, before | n/a | -3 % |
| down windows, from 2022 | n/a | -7 % |
| up windows, before | n/a | +26 % |
| up windows, from 2022 | n/a | +21 % |
Strategy-sides whose best close is above random by 0.2 point or more but whose realised is not: down before 2 of 21,
down from 2022 1 of 21, up before 0 of 19, up from 2022 1 of 21.
Trade length: 47 % of trades last one bar, 62 % one or two; trades of 1-2 bars sum to -834 points realised, trades of
3 bars or more to +43,312. Daily long trades of 3+ bars in down windows from 2022 (1,764 trades): best close 5.96 %
against 4.69 % random, realised -1.04 % against -0.86 %. The best close's bar: 37 % to 58 % of peaks in the first half
of the trade, in every group.
