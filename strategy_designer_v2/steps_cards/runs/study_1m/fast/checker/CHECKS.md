# The checker's answers (study 1M, second wave)
| # | What | Answer | Files |
|---|---|---|---|
| 1 | The shared judge `fast.py` | HOLDS for the bar (daily returns, Sharpe, t, late, final); five things to know, below | `my_judge.py`, `check_judge.py`, `check_modes.py`, `judge_*.json`, `modes.json` |
| 2 | The bot's own figure, finding 11 (+55 and +42 % a year) | HOLDS as arithmetic, on what was rebuilt; what it hangs on, below | `rebuild_bot.py`, `rebuild_traded.py`, `check_orders.py` and their `.json` |
| 3 | crowd's panic_worst15, to 2021 | withdrawn by its author; no choice of coins, but too fast and too dear, below | `panic.py`, `panic_check.py`, `panic_fills.py`, `panic_others.py` |
| 4 | Finding 11 on Kraken's mark price | HOLDS (+55.2 to +53.4 % a year); the hourly strategies alone lose a seventh, below | `fetch_mark.py`, `mark_reprice.py`, `rerun_intraday.py` |
| 6 | premium's us_buyers, to 2021 | BROKEN by a condition written before, narrowly: no error in it, but not shown to be more than a rising market | `us_buyers.py`, `us_buyers_same.py`, `us_buyers_days.py` |
| 7 | size's falls in agitation, to 2021 | the rebuild HOLDS; but on the coins of the time, from 2018-08, t 3.23 misses the bar 3.6 (corrected 2026-12-24) | `falls.py`, `falls_dead.py`, `falls_*.json` |
| 8 | `together.py`, the candidates beside the bot | the table HOLDS as arithmetic; what flatters it, below | `together_check.py`, `together.json` |
| 10 | direction 21, the moving list | the partial and the full table HOLD, the settled coins too; the gap sits in coins just arrived on the list or low on it, below | `moving_lists.py`, `moving_dead.py`, `moving_young.py`, `moving_positions.py`, `moving_book.py`, `moving_hourly.py`, `moving_settled.py` |
| 11 | finding 42, each coin's and year's own cost | HOLDS (+47.3 %); at the mark as well +43.4 %; from 2025 +13.0 %, not told apart from zero | `cost_mark.py`, `spread_check.py` |
| 12 | facts A21, F1, A12, B11 of the register | F1 and B11 HOLD; A21 and A12 hold more weakly | `fact_hot.py`, `fact_hot_kraken.py`, `fact_middle.py`, `fact_days.py`, `facts_fetch.py` |
| 13 | facts F4, F6, A23, C12 of the register | F4 HOLDS; F6 HOLDS but is the same thing twice; A23 holds on its definition, more weakly around it; C12 holds more weakly | `fact_season.py`, `fact_shared.py`, `fact_learn.py`, `falls_moments.py`, `falls_costs.py` |
| 14 | facts B19, B26 of the register | B19 HOLDS, on the coins of the time too; B26 is not broken on its moments, but new moments do not show it | `fall_hour.py`, `fall_shaken.py`, `fall_shaken_when.py`, `falls_more_fetch.py` |
| 15 | fact B29, against or with the last day on shaken days | HOLDS MORE WEAKLY: made again on the market's day, gap between the sides not told from 0 | `fact_sides.py`, `fact_sides2.py` |
| 16 | fact A38, the rise that holds falls behind in the hard years | HOLDS MORE WEAKLY: the split is there on its definition, its hard side rests on 2026 | `fact_high.py`, `fact_high2.py` |
| 17 | fact C16, the exchange's value to the bot | HOLDS: +0.0144 % a day at Hyperliquid's price, +0.0074 at Deribit's | `fact_venues.py` |
| 18 | facts C15 and C16 (table 1), what cost kills | C15 HOLDS; C16 HOLDS for the lines rebuilt, its two lines on the 106 effects NOT CHECKED; "empty" is shown for falls of 2 hours only | `fact_cost.py`, `minute_fetch.py` |
| 19 | fact F16, our coins against coins that looked the same at the time | HOLDS on its definition (25 euros, 12); but a match on a longer past brings it to 14 to 18, not told from 0: "up to 21 of 36" is the top of the range | `fact_choice.py`, `fact_choice2.py` |
| 20 | finding 63, the 19 coins the live bot trades | HOLDS: +35.6 % a year against +46.8; at the mark +31.8 against +43.0 | `live_19.py` |
| 21 | C16's two lines on the 106 effects | HOLDS; 14 ways of trading them less, none pays | `fact_effects.py` |
| 22 | finding 65, variant 14, the book of six true ideas | HOLDS (0.61 for 0.54, equal from 1996); even the best weights read afterwards stay under 0.86 | `fact_book14.py` |
| 23 | findings 66 and 67 (C17, C18): Kraken by seconds, waiting orders | both HOLD on CRV (36 windows); on ETH C17 holds, C18 rests on few rounds | `seconds_fetch.py`, `fact_seconds.py`, `fact_seconds2.py` |
| 24 | finding 64 (B35), forced sales and the return after a shared fall | HOLDS: link -0.04 for -0.06; a third gauge, positions closed on Binance, says no too | `forced_fetch.py`, `fact_forced.py` |
| 25 | C20, Kraken's books empty at 22:00 UTC | HOLDS: 8 evenings of 8 since June, 0 of 4 before; 26.5 bps a side for 9.4, back in two minutes | `fact_evening.py` |
| 26 | v28 against v8, full files and my own run of the 42 strategies | "no difference shown" is what the figures support: v28 +55 (52) euros a year at equal swing; the first files had a hole in 2025-26; mended, the claimed line (+18 (31) on alike coins, "not shown better") HOLDS | `two_engine.py`, `two_verdict.py`, `two_holes.py`, `two_mended.py`, `fact_two.py`, `fact_two_whole.py`, `two_falls.py`, `two_bars.py`, `two_fourteen.py` |
| 27 | C20 for v8 and v28: orders at 22:00 UTC, 2025-01 to 2026-08 | v8 0.04 % of the account a year, under the mark of 0.1; v28 0.19 %, over it | `two_evening.py` |
| 28 | F16 settled (LONG.md): the money of 12 or 24 months close too | HOLDS: 16.8 (9.9) for 17.1 net in 2022-24, 9.5 (10.3) for 8.8; our coins' advantage is not shown | `fact_choice3.py` |
| 29 | finding 76, v28's honest figure on whole records; test 3's records | HOLDS, rebuilt without the author's files: 67.6 % a year becomes 36.5 %, nearly all of it the size; test 3 had no hole for want of dates, but its own guard would not see one | `whole_own.py` |
| 30 | v8's own final test (December), on whole records | HOLDS: passes the five checks, Sharpe 1.479 to 1.496; but it cannot see the last 20 months: v8 could have lost 16 % since January 2025 and still pass | `v8_final.py` |
| 31 | finding 82: on whole records today's rules do not choose v28 | HOLDS, the same 33 found from other machines' records; but v28 less 3 strategies is a largest set too: the 8 other changes are the tie-break's | `choice_again.py`, `choice_again2.py` |
| 32 | finding 83, v28 against v8 on "whole" records (test 3) | the figures come back, but its day files are not December's prices: on the bot's prices December's own +9.5 (3.2) comes back; it had no hole. Since 2023 still nothing: +2.0 (5.4) | `test3_again.py` |
| 33 | finding 84 (3), gains in falls to 2021 and since | HOLDS as measured (0.78 and 0.01); "nothing else" is too strong: what a strategy pays in costs persists too; nothing to choose on | `fall_again.py`, `fall_again2.py` |
| 34 | finding 82, the walk: today's rules again at 24 dates | HOLDS: 43.7 % a year, Sharpe 1.956, for 43.6 and 1.957; between tied choices 36.5 to 51.0 % and 1.88 to 2.09 | `walk_again.py` |
| 35 | dig 19 (the bot and its opposite), before its rule | my own lists and worst jumps, and the ways it could pass falsely; no result of the pair computed | `opposites_lists.py` |
| 36 | finding 91, the bot's being right in the hard years | the figures HOLD; about 32 of the 50 bps of v8's fall is what choosing the worst years makes with a constant skill (5 in 100 as large); replay: 44 in 100. What fell is the timing of the market, not the choice of coins | `right_again.py` |
| 5 | `scales/share/large_moves.py` | HOLDS: no forecast knows its future | `check_large.py`, `large.json` |

## 1. `fast.py`
**Second version (2026-12-24): HOLDS, 54 comparisons, no difference.** `judge_*.json` are those of this version; the table below is the first version, whose faults were fixed.

Own judge written from the header's words, bar by bar; 9 made-up signals x 1h, 4h, 1d x as decided and one bar late, days to 2021. Largest gap on a day's return: under 1e-16; every Sharpe the same. The late and final modes were run on made-up prices only (no real price after 2021 read): right first and last day, second final read refused.

| Fault or limit | Measured | What to do |
|---|---|---|
| "gain a trade after costs" and "longs, shorts: after costs" leave out the cost of getting out when a trade ends flat | rare trades of 3 bars: 1h -2.4 shown, -11.9 true; 4h +8.5 shown, -1.0 true; 1d +52.7 shown, +43.2 true | Read bar (b) on the late Sharpe, never on this line |
| `panel("15min")` is not 15 minutes: one bar in four has a price, and the bar 00:00-00:15 holds the close of 01:00 | BTC 2021-06: 720 prices in 2,880 bars. "One bar late" gives the same figure as on time (Sharpe -3.97 and -3.97), so that test tests nothing | Do not use it; `panel_from` with true 15-minute closes |
| The money traded only to keep positions equal is not charged (the engine charges it) | always long: 4.8 % of the account a year at 1h, 2.1 at 4h, 0.9 at 1d; always short: 11.5, 5.7, 2.4 | Matters for a bet always in position decided at 1h |
| Before a coin has a funding rate (all days before 2020) it supposes +8.7 % a year, which a SHORT receives | always short, 1d: Sharpe -1.53 with it, -1.59 without | Show a short bet without it |
| "One bar late" fills at the last price seen when the next bar has none | 1h: 3.1 % of the bars; last hour reverses, late: Sharpe -7.40, -8.40 when filled at a price that exists | Only for bets on thin coins |

## 2. Finding 11
**Five daily strategies, the most held (13 or 14 of the 14 windows), from raw prices with own signals and own account.** 175,061 coin-days, 12,324 of them held: none differs. Largest gap: position 0.000005, return 0.00001. Every signal is a rolling window ending at the bar and the position earns from the next close: no position uses a later price. The share traded differs on PEPE only (up to 0.47 on a day, under 0.2 % of a strategy's trades in all; probably its price rounded in the engine's files, not traced).

**Weights.** Made again with own solver:
| Weights made from | Largest gap with the study's daily series |
|---|---|
| the windows before only | 0.000002 |
| with the window itself | 0.0023 |
| all windows | 0.0031 |

So a window's weights use only the windows before it.

**The table**, own weights, costs and funding: +55.2 % a year (Sharpe 1.77) with the trades sent, +42.3 % (1.60) with every trade; each year the same as the study's.

**The 82 % of trades sent** (measured by the study on v28, not on this replay): for the 60 daily strategies here one order a coin a day is 76 % of the strategies' own trades. 82 % is on the careful side. Not measured for the 4h and 1h ones.

**What it hangs on**
| | A year | Sharpe | A year from 2025 |
|---|---|---|---|
| As published | +55.2 % | 1.77 | +14.2 % |
| Without its 10 best days of 1,690 (its worst kept) | +25.2 % | 1.24 | -4.1 % |
| Without its 2 best coins (ZEC, ETH) | +36.2 % | 1.65 | +3.5 % |

Each at its own size for a 20 % worst fall. No coin carries it (all 25 earned; the best, ZEC, 18 of 220 points). November 2024 alone gave 40 of the 220 points. 37 months of 56 up. It holds 0.33 times the account on the middle day, at most 1.97.

**Filled one hour after the close it decided on:** the 5 strategies together, Sharpe 0.79 becomes 0.70 (t of the difference -0.8): no sign that they live on a price they cannot have. One of them does lose most of it (volatile down day: 0.54 to 0.15).

**Not checked:** the 71 other strategies' signals (the sixteen 4h and 1h ones included); who is held in a window. That list is not free of hindsight: step 5's verdict is read on all years (`judge_rule.py` says so), and the ideas were written in 2026.

## 3. panic_worst15 (to 2021 only)
| | t | Sharpe |
|---|---|---|
| Theirs | 3.38 | 1.69 |
| Mine, their choices (4 coins at least, log returns) | 3.36 | 1.69 |
| Mine, from the words alone: 6 coins at least; 2 coins | 3.03; 1.36 | 1.60; 0.66 |
| Filled in the 1st, 2nd, 5th, 10th minute | 3.02, 2.61, 2.03, 1.42 | 1.51, 1.31, 1.02, 0.71 |
| 15 minutes late | 1.11 | 0.56 |
| At 15 bps; double cost | 1.83; 0.63 | 0.92; 0.32 |

155 separate panics (35 to 46 a year), 63 of 100 won: t by panic 3.15, by week 2.97, by month 2.79; without the best 5 panics 2.24. Neighbours: 7 of 8 at t 2.8 or more. It earns 21 bps a dollar traded and trades 105 times the account a year: the cost in a panic on Kraken decides, and it is not known. 

On the 50 pairs most traded at the time without its 20 coins (dead ones in): t 5.43 at the close; filled in the 1st, 2nd, 5th minute 4.71, 4.29, 3.39 (12 to 14 % of the trades had no price in that minute and are counted without a cost of waiting); 15 minutes late 1.13. In the 1st minute at 15 bps 2.85, at 20 bps 0.95. A true effect to 2021, of minutes, at a cost nobody has measured in a panic.

## 4. Finding 11 on the mark price
Positions unchanged, paid at the mark's move instead of the last trade's, from each coin's first Futures day. The sixteen 4h and 1h strategies were rerun by the engine to have their positions bar by bar: each gives back its `joined/` file (same days, gap under 1e-8).
| Each at its own size | A year, last trade / mark | Sharpe | From 2025 | t of the difference |
|---|---|---|---|---|
| All 76 | +55.2 / +53.4 % | 1.77 / 1.72 | +14.2 / +12.9 % | -2.4 |
| All, every trade paid | +42.3 / +37.4 % | 1.60 / 1.55 | +8.0 / +6.5 % | |
| Daily (60) | +40.4 / +40.7 % | 1.50 / 1.49 | +15.7 / +15.1 % | -0.5 |
| 4h (5) | +9.9 / +11.1 % | 0.69 / 0.76 | +3.0 / +3.2 % | +3.4 |
| 1h (11) | +11.1 / +9.0 % | 0.95 / 0.82 | -0.9 / -1.5 % | -5.5 |

Sum of the days in points, last trade / mark, the size kept:
| | 2022 | 2023 | 2024 | 2025 | 2026 to 08-31 | All |
|---|---|---|---|---|---|---|
| All | 49.8 / 51.4 | 51.7 / 46.2 | 91.6 / 90.6 | 25.6 / 24.8 | 1.3 / -0.1 | 220.0 / 212.9 |
| 1h | 22.1 / 21.2 | 5.7 / 1.5 | 24.5 / 23.5 | 12.7 / 12.6 | -13.1 / -14.1 | 51.9 / 44.7 |
| 4h | -7.7 / -5.9 | 4.2 / 6.6 | 45.5 / 46.4 | 1.0 / 1.3 | 6.0 / 5.9 | 49.0 / 54.3 |

The hourly strategies' loss is small and steady, most of it in 2023: a part of what they earned was the last trade being old. Last trade against mark at the hour's close, middle case: 16.4 bps in 2022, 9.8, 4.9, 3.9, 3.4 in 2026; in 2022 the last trade did not move in 30 % of the hours.
Not tested: decisions taken on the mark; fills away from the mark (a real order pays the ask or gets the bid).

## 6. us_buyers (to 2021 only)
Conditions written before the result in `us_buyers.py`. Beyond the market = the day's return less beta x holding every coin.
| | t (bar 3.3) | One hour late | Beyond the market (2 asked) | 2018 to 2021: t, beyond the market |
|---|---|---|---|---|
| Theirs, as claimed | 3.69 | 3.11 | 2.12 (their own measure) | 2.4, - |
| Mine, from the words | 3.23 | 2.84 | **1.90** | 1.94, 1.54 |
| Mine, with their choice (Kraken's last price kept in its empty hours) | 3.60 | 2.96 | 2.35 | 2.21, 1.84 |
| Holding every coin, same days | 3.65 | | | |

The two versions differ on 53 days of 1,786. One day, 2021-02-23, is worth 22.8 points: one version had just gone out, the other had not. Theirs without its 5 best days: beyond the market 1.93; without 10, 1.24.
Passed: the placebo (2,000 shifts, 2018 to 2021, beyond the market: 2.9 of 100 as good, 1.5 for their version; 5 allowed); rule 17, the 25 pairs most traded at the time, 2018 to 2021: Sharpe 0.81, one hour late 0.74, beyond the market t 1.21. It is not merely "long after a rise": that rule gives t 1.27 and 18 % of its hours.
201 buying stretches, 60 of 100 won; 2017 alone is 157 of the 320 points, 2018 and 2019 together 4.

## 7. Falls in agitation (to 2021 only)
Conditions written before the result in `falls.py`; all passed. "Our 25" holds 18 coins to 2021.
| | t | Sharpe | 4 h late, Sharpe | Beyond the market, t | A quantity bought once, Sharpe | Without the 10, 20 best days, t |
|---|---|---|---|---|---|---|
| Theirs, our 25 on Kraken | 4.40 | 1.85 | 1.71 | 2.93 | - | 3.21, - |
| Mine, the same (daily correlation 0.9994) | 4.37 | 1.83 | 1.73 | 2.90 | 1.76 | 3.18, 2.10 |
| Mine, the 25 pairs most traded at the time, dead ones in, Binance from 2017-10 | 4.30 | 2.11 | 1.94 | 3.89 | 1.95 | 3.08, 2.03 |
| Mine, the 50 most traded without our 25 | 3.51 | 1.77 | 1.60 | 3.50 | 1.65 | 2.07, 0.99 |

By episode (246 on Kraken, 78 of 100 won) t 5.79, without the 5 best 6.21. Without March 2020 and May 2021 4.71. At 30 bps a side Sharpe 1.50. The 7 stopped coins of the time list were mostly renamed ones; without them t 4.20. The choice "5th of 5 parts" cannot be undone; t 4.37 is above the bar for 106 variants (3.6), but the other coins live the same days and are no independent years.
`falls_dead.json`: the gain by the market's days before.

**Correction (2026-12-24).** The time list's t 4.30 counts 2017-10 to 2018-08, when few pairs had the history needed. On its author's days (from 2018-08-26) I find t 3.23, he finds 3.17, daily correlation 0.993: we agree, and the bar of 3.6 is missed (`falls_gap.py`).

## 8. `together.py` (2018-09 to 2021)
All correlations within rounding (0.005), all Sharpes equal: bot 2.62, half in learning 4.59, half in twins 3.68.
| Half the risk in | Sharpe |
|---|---|
| learning, as published (Binance's closes) | 4.59 |
| learning, Kraken's closes; and one hour late | 3.97; 4.11 |
| learning, Kraken's closes, 15 bps; 20 bps | 3.07; 2.25 (under the bot alone) |
| twins h, as published; 15 minutes late | 3.68; 2.96 |
| twins on the 25 coins the bot trades; 15 minutes late | 2.52 (under the bot alone); 2.78 |

By week the bot alone is 2.22, with learning 3.93, with twins 3.35. The bot's 2.62 to 2021 is 1.77 from 2022: at that level, learning at half of its Sharpe gives 2.44, twins at half 2.45 (correlations kept).

## 9. Kraken Futures' candles open at the old trade: does it touch what trades today?
**The fault: CONFIRMED** from the trades themselves (`candle_check.py`, 12 days 2023 to 2026, hours with a trade; BTC 2 hours a day only):
| Of 100 hours | BTC | GRT | CRV | ZEC |
|---|---|---|---|---|
| Open = the close before | 100 | 100 | 100 | 100 |
| Open = the hour's first trade | 4 | 1 | 8 | 3 |
| Low, high = its own trades' | 100, 100 | 61, 67 | 88, 86 | 80, 84 |
| Low, high = with the old close added | 100, 100 | 98, 99 | 100, 99 | 99, 99 |
| First trade from the open, middle, bps | 1 | 39 | 12 | 12 |

**The live portfolio (v8_24coins): the fault alone hardly moves it.** No strategy of the 15 reads an open; two, both daily, read a high and low (weights 0.333 and 0.1 of 1.969 in all). A day's high or low is the old trade on at most 8 days of 100 (TRX, GRT 19 to 21, BTC 1, ETH under 1).
`live_high_low.py`: 19 of the 24 live coins (the research coins; LINK, SHIB, SOL, UNI, XLM left out), Futures' first day to 2026-08-31, equal money a coin; my rebuild gives the engine's position on 6,954 of 6,954 coin-days (279 held).
| | Held coin-days | Positions that differ | Money placed otherwise | Gain, points, as read / corrected |
|---|---|---|---|---|
| 077-01.b1 (0.333), the fault alone | 257 | 15 (6 %) | 0.9 % | -1.5 / -1.7 |
| 030-03 d1 (0.1), the fault alone | 2,149 | 291 (14 %) | 2.3 % | +11.7 / +12.3 |
| 077-01.b1, all bars from the mark, paid at the mark | 280 | 121 (43 %) | 17 % | -1.3 / -0.6 |
| 030-03 d1, the same | 2,233 | 1,474 (66 %) | 17 % | +10.3 / +9.8 |

The mark set before the result (1 held day in 20, or a tenth of the gain) is passed on the count by both, and on the gain by the first alone, on 0.2 points in four and a half years. Two replay strategies that read them: 4 and 9 % of positions differ, gain unchanged to +0.5 points.
Against the mark, most of the difference is not this fault: it is the mark's own highs, lows and closes, another price than the last trade.
**The two 4h strategies of v28 that read a high** (`v28_4h_high.py`, same coins and days, asked before v28 goes live): **they can be left as they are.** Both read the highest high of the 6 or 12 bars before; an old trade can only matter in the first bar of that stretch. 6,756 such bars corrected from the trades. My rebuild gives the engine's position on 2,904 of 2,904 coin-days (467 held), and bar by bar on 56,916 of 56,916 for the first.
| | Held coin-bars | Positions that differ | Money placed otherwise | Gain, points, as read / corrected |
|---|---|---|---|---|
| 133-01 g2 (weight 0.030 of 1) | 12,331 | 363 (2.9 %) | 0.6 % | +1.3 / +1.1 |
| 019-03 b1 (0.008) | 39,583 | 1,358 (3.4 %) | 0.4 % | +65.8 / +65.9 |

Both are under 1 held bar in 20. The first's gain moves by more than a tenth of itself, but on 0.2 points: it earns next to nothing here (Sharpe 0.05).
**Not measured:** the other daily readers: 19 of the replay's 21, and v28's (8 of its 10 readers are daily). The study session judged the samples enough.

## 10. Direction 21, `moving` (2022 to 2024): prepared before its result
**The lists** (`moving_lists.py`, made from Binance's archive before opening the author's): 81 coins in all, as theirs. List (a): the same 25 coins in 10 quarters of 12; list (b): in 10 of 11.
| Difference | Theirs | Mine | Why |
|---|---|---|---|
| (a) 2023-Q1 | FTT | CRV | FTT last traded on 2022-11-14; the archive goes on with empty bars. A dead coin takes a seat: 24 coins work that quarter |
| (a) and (b) 2024-Q3 | LTC; ARB | ENA | ENA was listed 90 days before to the day; a rounding of the rule, no fault |

**Who dies while on the list:** LUNA (2022-05-12) and TOMO (2023-11-14) only, both in (a), none in (b). FTT is on no list on the day it falls; the other coins that end were not on the list then either.
**What the account should lose** (`moving_dead.py`; the five daily strategies rebuilt, held in those windows): on LUNA two of five were in, bought at the closes of 2022-05-08 and 05-09 and added to, and lose 62 and 58 % of their share; together -0.11 % of the account at size 1 (13 % of the weights followed). On TOMO one of five was in, short: -2.7 % on its last day.
`moving_young.py`: 64 of the 300 seats of (a) had under 475 days of history (11 of 25 in 2024-Q4): too few for a strategy that looks at the year's agitation.

### The partial table (2022 to 2024, 60 daily and 4-hour strategies): HOLDS; nothing in the run makes the others' 0.85 too low
| Asked | Found (`moving_positions.py`, `moving_book.py`) |
|---|---|
| Positions of five daily strategies, from raw prices, on all 89 coins of its files | 200,441 coin-days, 12,626 held: 5 differ (one threshold touched on 2023-08-16, MASK and NEAR). 64 of the coins are not ours |
| The account, own weights, seats, costs, funding | (a) 1.22, fixed 1.78, ours 1.51, others 0.85: the same, each year; largest gap on a day 0.000003 |
| Costs, funding, entries | others / ours: both at 9.5 bps 0.96 / 1.59; without funding 0.87 / 1.58; no cost, no funding 1.35 / 2.03; entries and exits free 0.85 / 1.51. Every day held has a funding rate on file |
| New listings | without the first 180 days of the perpetual 0.86 / 1.50; without the first year 0.70 / 1.45 |
| Coins | others without LUNA 0.93, without their 5 worst 1.08; ours without their 5 best 1.16 (picked after) |

**How sure the gap is.** Others less ours: -0.66, error 0.40; 4 of 100 draws of 30-day blocks give 0 or more. In 2023 the others were ahead (1.43 / 1.16). (a) less fixed: -0.56, error 0.23. Months: November 2024 and November 2023 are the largest for fixed; without the 3 best and 3 worst months of the difference (a) 0.76, fixed 1.21: smaller, still there.

**Where the gap sits (a second look, after the first table; small numbers, a lead and not a proof):**
| Sharpe | Others | Ours |
|---|---|---|
| The 12 most traded places | 1.24 | 1.23 |
| The 13 places below | 0.46 | 1.44 |
| 2023-24: on the list 4 quarters in a row or more | 1.61 (4 seats) | 1.54 (7 seats) |
| 2023-24: less than that | 0.91 (10 seats) | 1.65 (4 seats) |

The others that are large or have stayed do as well as ours; the shortfall is in coins just arrived on the list, or low on it. Ours in those same places did well, and ours were picked as alive in 2026: that part cannot be told from hindsight. Our coins when they are not among the 25 most traded: 1.77.

### The full table and the settled coins (c): HOLDS
| Asked | Found (`moving_hourly.py`, `moving_settled.py`) |
|---|---|
| Two of the ten hourly strategies (af0a2b52ce62, ac4f19e93ef6) from raw hourly prices, on SOL, BNB, LINK, MATIC, APT | 8,214 coin-days, 3,079 of them held or traded: none differs (largest gap 0.00001) |
| The list (c), my own lists from 2021-Q1 | the same coins in 11 quarters of 12; 2024-Q4 has LTC in theirs only (ENA's listing to the day, one quarter earlier): 1.82 becomes 1.81 |
| The account, 70 strategies | (a) 1.60, fixed 1.99, (c) 1.82, its ours 1.66, its others 1.72; each year the same; no coin-day counted twice between `days/` and `days_c/` |

**What it carries.** (c) others less ours +0.06, error 0.45: no difference seen, which is not a proof that there is none. The others there are 56 coin-quarters: without SOL 1.36, without BNB 1.63, without LINK 1.65, without MATIC 1.98. (c) less fixed -0.17, error 0.22; (c) less (a) +0.22, error 0.18.
The other 63 strategies' signals were not rebuilt.

## 11. Finding 42: the replay from 2022 with each coin's and year's own cost
**HOLDS: +47.3 % a year again.** At Kraken's mark and with those costs TOGETHER it is **+43.4 %**, not "about 45 %" (`cost_mark.py`). Own weights, funding, mark and account; size for a 20 % worst fall.
| Costs, 82 % of the trades sent | A year | Sharpe | 2022 | 2023 | 2024 | 2025 | 2026 to 08-31 | A year from 2025 |
|---|---|---|---|---|---|---|---|---|
| 250 USD orders, last trade (finding 42) | +47.3 | 1.65 | 41 | 49 | 130 | 26 | -1 | +14.8 |
| **250 USD orders, mark** | **+43.4** | **1.59** | 42 | 40 | 122 | 25 | -2 | **+13.0** |
| 2,500 USD orders, last trade | +36.7 | 1.48 | 34 | 40 | 103 | 19 | -8 | +7.4 |
| 2,500 USD orders, mark | +32.5 | 1.43 | 34 | 31 | 93 | 17 | -9 | +5.9 |

| Every trade paid | A year | Sharpe | A year from 2025 |
|---|---|---|---|
| 250 USD, last trade; mark | +36.3; +31.6 | 1.45; 1.39 | +9.2; +7.5 |
| 2,500 USD, last trade; mark | +23.6; +21.0 | 1.25; 1.19 | +1.9; +1.0 |

| Gain a day, %, compounded (plain) | 2022 to 2026-08 | From 2025 |
|---|---|---|
| 250 USD, last trade | 0.106 (0.115) | 0.038 (0.045) |
| 250 USD, mark | 0.099 (0.107) | 0.034 (0.040, error 0.048) |
| 2,500 USD, mark | 0.077 (0.083) | 0.016 (0.021, error 0.041) |

From 2025 the gain cannot be told from zero. The size is known only afterwards, but the size known at the end of 2024 is the same (9.14) and gives the same +13.0 %.
Money-weighted, one coin trades 4.1 % of the account a day: orders reach 250 USD at an account of about 6,000 USD and 2,500 at about 61,000. The live account (about 540 USD) is under both.

**The costs themselves** (`spread_check.py`; 60 moments drawn before any answer, own book from the raw order events, 58 answered): 250 USD 11.7 bps against the study's 11.9 for the same coin-years, difference -0.1, error 1.0; 2,500 USD 14.5 against 15.1, -0.6, error 1.3. They hold, to about 1 bp; 1 bp more or less makes +43.4 % a year +38.4 or +49.2 %.
Not checked: the 5 bps fee in 2022 and 2023; the 82 % for the 4h and 1h strategies; the study's coin-years without a figure (it takes the next year's).

**The first day of each window has no line** (`window_days.py`; asked by the study session). The figures above count 365 over the 1,690 days present; the calendar has 1,704.
| 250 USD, mark, 82 % | A year since 2022 | A year from 2025 |
|---|---|---|
| As above, days present | +43.4 | +13.0 |
| **On the calendar** | **+43.0** | **+12.9** |
| And the opening trades of those days charged (they have no line: 0.5 point in all) | +42.8 | +12.8 |

The day's gain is not lost from a position: the engine ends each window flat and starts the next one flat, so nothing is held on that day. A bot that runs on would have held: guessed from the last day's positions, +4 points of sum over the 13 changes (about +1 point a year), so the omission makes the replay slightly low, not high. A guess on 13 days, not to be added.

## 12. Four facts of the register (2022-01 to 2026-08-31 read; own code, raw prices)
Conditions written before each result, in the files. Costs are in none of these figures.

**A21, agitated rises led by bitcoin go on: HOLDS MORE WEAKLY** (`fact_hot.py`, `fact_hot_kraken.py`)
| Next 5 days of the average coin, bitcoin ahead / behind | Ahead | Behind | Difference (errors) |
|---|---|---|---|
| Claimed | 415, 16 of 20 up | -186, 6 of 21 | 601 |
| Mine, Binance, cut at the middle (-1.9 points, known afterwards) | 411, 16 of 20 | -161, 7 of 21 | 573 (2.9) |
| **Cut at 0, known beforehand** | 460, 15 of 18 | -150, 8 of 23 | **609 (3.1)** |
| Cut at the middle of the stretches before | 321, 13 of 18 | -161, 6 of 17 | 482 (2.1) |
| The same rule on Kraken's prices, cut at 0 | 341, 14 of 19 | 99, 10 of 22 | **242 (1.1)** |
| Every hot day, cut at 0: Binance; Kraken | 592; 554 | 28; 68 | 564 (3.9); 486 (3.0) |
| 2018-21 (Kraken), cut at 0 | 103, 12 of 22 | 299, 17 of 30 | -196 (-0.8) |

360 neighbours together (share hot, days, days ahead, agitation, gap between stretches), cut at 0: the sign holds in 96 of 100, 2 errors in 37 of 100; middle difference 404 bps, 1.6 errors. Weakest: up over 20 days in place of 30 (176, 0.8). Without 2023: 499 (1.9).
Kraken weakens it by the DAY a stretch is said to begin (10 of 41 begin on other days), not by the prices: Binance's days paid at Kraken's prices give 603. Bitcoin itself does the same afterwards (332 / -227).
**To say beside it:** the count "16 of 20" hangs on which day each stretch begins; nothing of it to 2021; it was one of 56 readings.

**F1, the middle coin loses to bitcoin every year: HOLDS** (`fact_middle.py`): behind in the 5 years on the lists of 30, 60 and 100, 15 of 15.
| 60 coins, % | 2022 | 2023 | 2024 | 2025 | 2026 to 08-31 |
|---|---|---|---|---|---|
| Bitcoin | -64 | 156 | 121 | -6 | -10 |
| Middle coin (claimed) | -84 (-84) | 56 (56) | -10 (-11) | -74 (-74) | -27 (-27) |
| Average coin | -78 | 151 | 37 | -64 | -17 |
| Middle coin if the average had done as bitcoin and coins swung as they did | -74 | 105 | 54 | -33 | -24 |

Quarter by quarter 2022 to 2024, a new list each: behind in 10 of 12, the average too.
**To say beside it:** a middle coin is behind its average because coins swing, not because they are bad: that alone gives nearly all of 2026's gap, half of 2022's, 2023's and 2024's, 4 tenths of 2025's. The rest is real, 2024 and 2025 above all: there the average coin is far behind too.

**A12, rises go on when coins are agitated and already up: HOLDS MORE WEAKLY** (`fact_hot.py`)
| Up over 30 days, bps the next day (errors) | Agitated | Calm | Difference | Without 2024 | Without its 5 best weeks | Less the average coin |
|---|---|---|---|---|---|---|
| 37 others (claimed 96, 3.1) | 56 (2.4) | -41 (-2.0) | 97 (3.2) | 44 (1.5) | 56 (2.1) | 9 (1.0) |
| Ours (claimed 76, 2.8) | 63 (2.7) | -14 (-0.8) | 76 (2.8) | 42 (1.5) | 45 (1.8) | 19 (2.1) |

Others, agitated, by year: -23, 97, 129, -50, -18.
**To say beside it:** it is the market's move in 2023 and 2024; on the other coins an agitated rise LOST in 2022, 2025 and 2026, only less than a calm one in two of the three.

**B11, the daily strategies' choice of days, trend taken out: HOLDS** (`fact_days.py`; positions from 2022 are my own)
| Bps of the account a day | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|
| Claimed, the rest | 0.96 ± 0.32 | - | 0.90 ± 0.34 |
| Mine | 0.96 ± 0.32 | 1.10 ± 0.24 | **0.92 ± 0.34** |
| Raw values; fitted on all the days before; twenty things in place of ten | 0.84; 0.96; 0.94 | 1.15; 1.07; 1.07 | 0.77 ± 0.32; 0.91 ± 0.33; 0.91 ± 0.33 |
| The trend NOT taken out | 1.49 ± 0.38 | 1.35 ± 0.28 | **0.65 ± 0.42** |

2025-26: slid in time, 0.9 of 100 do as well; without its 10 best days 0.24, without its 10 best and 10 worst 0.70.
**To say beside it:** taken whole, these strategies' choice of days did fall (1.35 to 0.65, 1.6 errors from zero): "as before" is true only of the part left once a trend that turned bad is removed, and the strategies were chosen on all these years.

## 13. Three more facts of the register (own code, raw prices; conditions written before each result)
**F4, coins soar only in months when bitcoin rises over 5 %: HOLDS** (`fact_season.py`). The same 11 months, 11 of 11.
| | Seasons | Of them bitcoin over 5 % | Bot's gain in them, of 100 |
|---|---|---|---|
| Calendar months | 11 of 56 | 11 | 70 |
| 30 other ways to cut the days in 30s: least, middle, most | 7, 10, 12 | 77, 96, 100 of 100 | 56, 78, 85 |
| Every start day | 300 of 1,675 | 282 (94 of 100) | 77 |
| Seasons named only by coins that are not ours | 10 | 10 | 70 |

The bar moved (24 ways): from 6 of 100 coins gaining 40 % up, at most one season falls outside bitcoin's rises; lower bars let 2 to 9 out. The exceptions on other days: December 2023, April 2024, late November 2024: bitcoin had just risen, the others followed.
**To say beside it:** it goes one way only: 45 of 100 such rises of bitcoin are a season.

**F6, the bot earns 70 % of its money in those months: HOLDS, and it IS the same thing twice** (same file)
- The average coin's month, its rises and falls apart, explains all of the bot's extra there (1.27 % a month seen, 1.38 explained, -0.11 left, 0.8 errors) and 74 of 100 of the swing of its months.
- The 11 best months of our average coin hold 76 % of its gain, the 11 best of bitcoin 69 %, its own 11 best 86 %; 11 months at random 19 % (95th of 100: 41).
- Three months had as large a rise of our coins without a season: the bot made 1.12 % in them, against 1.42.

**To say beside it:** "the bot lives on large rises of its coins"; the word season adds nothing. What is its own: in the 45 other months our coins lost 7.8 % a month on average and it did not lose (+0.14).

**A23, a fall comes back when nearly all coins fall together: HOLDS on its own definition, MORE WEAKLY on its neighbours** (`fact_shared.py`; perpetuals from 2022, from one hour later, each fall counted once)
| Next 24 h of the average coin, bps | Falls | Mean (error) | Up |
|---|---|---|---|
| Claimed: every hour in it (63 blocks of 3 days; the "7" of the register is 2026 alone) | - | 236 (68) | - |
| Its definition: every hour (70 blocks) | - | 276 (64) | - |
| **Its definition, each fall once** | 41 | **242 (73)** | 31 |
| By year 2022, 23, 24, 25, 26 | 4, 0, 15, 18, 4 | 594, -, 340, 122, 56 | 4, -, 13, 12, 2 |
| Without its 3 best falls | 38 | 152 (57) | 28 |
| The same without the condition on cost | 68 | 77 (59) | 45 |
| Mine: agitated and falling, 2 coins in 3 | 87 | 93 (52) | 57 |
| Mine, at Kraken's mark: at once; 1 h; 4 h late | 84 | 65 (48); 94 (53); 59 (46) | 54; 55; 49 |
| **Mine, 2018-21** | 59 | **226 (69)** | 40 |

540 neighbours, over any hour's gain: above 0 in 84 of 100 in 2022-26 (2 errors in 19), 91 of 100 in 2018-21 (38). The more coins, the more it comes back, in both periods: 6, 12, 45, 95 bps by share in 2022-26; 27, 19, 85, 204 in 2018-21.
**To say beside it:** its size since 2022 comes from the condition "moves 13 times its cost", a line drawn on 2022-26 itself, which leaves 2023 empty; without it, about a third of the size. Its list of 41 is in `fact_shared.json`.

**C12, learning only in that state: HOLDS MORE WEAKLY** (`fact_learn.py`; Binance's perpetuals, study: spot)
| | Net bps a dollar | Accounts a day | % a day (error) |
|---|---|---|---|
| Everything (claimed -4.3, 6.3, -0.27) | -4.7 | 6.3 | -0.30 (0.09) |
| **In the state (claimed +5.7, 2.6, +0.15)** | **+4.1** | 2.6 | **+0.11 (0.07)** |
| Purchases in the state (claimed +8.9, 1.4, +0.13) | +7.7 | 1.4 | +0.11 (0.05) |
| In the state at Kraken's mark; one hour late | +4.5; +1.3 | 2.6 | +0.12 (0.07); +0.03 (0.07) |
| The line of 13 known beforehand (365 days before) | +3.9 | 2.7 | +0.11 (0.07) |
| Not in the state | -6.5 | 4.6 | -0.30 (0.07) |

By year: -0.14, 0.11, **0.41**, 0.11, 0.02 % a day. Its best month (March 2024) is 51 of its 183 points; without it 0.08, without the 3 best 0.03, without the 10 best days 0.00. 26 months of 56 up; worst fall 54 %. The state slid in time does as well 0.8 times in 100.
**To say beside it:** 2024 alone is 151 of the 183 points; without that year 0.02 % a day.

### A23 on the design session's definition (`design_check/`), other prices, coins of the time, costs of those hours
**HOLDS, more weakly on the coins of the time since 2022 (2.2 errors above an ordinary day). The hindsight of today's coins is there and small: 0.24 of 1.24 points.** (`falls_moments.py`, `falls_costs.py`; one entry a moment, bought an hour after the sign, 24 h, average coin; mean % (error), up of moments)
| | 2018-21 | 2022 to 2026-08 |
|---|---|---|
| Claimed, Kraken, today's 24 | 1.77 (0.77), 86 | 1.19 (0.48), 109 |
| Mine, the same | 1.71 (0.72), 55 of 83 | 1.19 (0.48), 72 of 109 |
| Same moments paid on Binance | 1.63 (0.68), 53 of 83 | 1.24 (0.47), 72 of 109 |
| Kraken's mark a minute after each order, 19 coins, from 2022-04 (last trades, same coins: 1.28) | - | 1.29 (0.47), 71 of 103 |
| **The 25 most traded of the time, dead in: sign and gain on them** | **1.15 (0.74), 55 of 85** | **1.02 (0.49), 63 of 107** |
| The same, none of our coins | 1.47 (0.87), 45 of 67 | 0.93 (0.55), 55 of 96 |
| An ordinary 24 h of the coins of the time | 0.15 | -0.06 |
| **Hindsight: today's 24 less the coins of the time, same moments** | 0.23 (0.16) | **0.24 (0.11)** |

Before 2019-07 fewer than 25 coins were listed long enough (2 to 19). By year, coins of the time: 0.64, 1.87, 0.52, 1.67, 1.95, 1.80, **-0.04 (2024)**, 1.18, **-0.52 (2026)**; today's 24 gave 1.75 and 0.61 in those two.
Coins that have stopped since gave 0.58 (193 coin-moments), those off today's 40 1.19, today's 40 0.97. LUNA lost 58.6 and 97.0 in two of them, counted.
Neighbours on the coins of the time: 12 of 12 above 0; half of the coins 0.2 to 0.4, 3 in 4 1.2 to 1.8, 9 in 10 1.9 to 2.4. Four hours late 0.93, 48 h 1.04.

**Costs of those hours:** 369 books of 412 asked, at the buying and selling hours of 103 moments, orders of 250 USD: buying 12.3 bps against 10.6 for the year (x 1.16), selling 10.7 against 10.4 (x 1.03). In and out 0.23 %.
**Net at the mark, today's coins: 1.05 % (0.47) a moment, 0.067 % a day of an account wholly in it; 2,500 USD 1.01 and 0.064.** By year from 2022-04: 1.75, 0.91, 1.44, 0.86, 0.36. Without its 5 best 0.41 (0.38); without the 5 best and 5 worst 1.00 (0.28).
**Worst:** -17.1 % net in one day (the coins of the time: -15.7 on 2022-05-09, -15.3 on 2022-11-07, -13.4 on 2024-07-04). Inside the 24 hours the lowest point is -2.0 % in the middle case, -7.3 one time in 10, -19.6 at worst. The best, +18.9, is 2022-05-12, three days after the worst.
**To say beside it:** without its 5 best moments of 107 it is 0.47 (0.43) on the coins of the time: about a moment a year pays for the rest.

## 14. B19 and B26 (own code; conditions written before each result, in the files)
**B19, two thirds of the coins down by a usual day, bought an hour later, kept 24 h: HOLDS, on the coins of the time too** (`fall_hour.py`; mean % (error), up of falls)
| | 2018-21 | 2022 to 2026-08 |
|---|---|---|
| Claimed | 3.14 (0.87), 64 | 1.30 (0.48), 105 |
| Mine, our 25 | 3.22 (0.97), 46 of 64 | 1.26 (0.48), 64 of 104 |
| **The 25 most traded of the time, dead in** | **2.27 (0.85), 54 of 74** | **1.14 (0.46), 64 of 94** |
| None of our coins | 2.31 (0.81), 55 of 74 | 1.04 (0.52), 60 of 95 |
| An ordinary 24 h of the coins of the time | 0.23 | -0.03 |
| Our 25 less the coins of the time, same falls | -0.07 (0.20) | 0.29 (0.10) |
| Kraken's mark a minute after each order (Binance, same: 1.16) | - | 1.10 (0.47), 64 of 102 |

Falls counted at each quarter of an hour; 148 of their 169 found within an hour. Their minute, on 25 drawn: 24 to the minute, one an hour apart.
Coins of the time by year since 2022: 1.03, 2.48, 0.75, 0.99, -0.24.
| Kept 24 h, bought after | 15 min | 1 h | 2 h | 4 h | 8 h | 24 h |
|---|---|---|---|---|---|---|
| Our 25, since 2022 | 1.27 | 1.26 | 1.23 | 1.05 | 0.77 | 0.26 |
| Coins of the time, since 2022 | 1.21 | 1.14 | 1.13 | **0.58** | **0.22** | -0.28 |
| Coins of the time, 2018-21 | 2.46 | 2.27 | 2.35 | 2.15 | 2.06 | 0.12 |

Room on the coins of the time, since 2022: half of the coins 0.31, 0.6 0.66, 3 in 4 1.89, 9 in 10 2.26; no usual day asked 0.73, half of one 0.76, 1.5 1.25, 2 1.49; **without asking for agitation 0.15**. All above 0 in both periods.
Costs of those hours (115 books of 120, 30 falls): 250 USD, buying 13.9 bps against 11.1 for the year (x 1.26), selling 11.4 against 11.0; 2,500 USD, buying 19.3 against 12.8 (x 1.5).
Net at the mark, our coins: **0.84 % (0.47) a fall, 0.053 % a day** of an account wholly in it (claimed 1.04 and 0.07); 2,500 USD 0.76 and 0.048. By year from 2022-04: 0.88, 1.29, 0.62, 1.00, -0.26. Worst day -18.9; lowest point inside the 24 h, coins of the time: -2.2 middle, -7.0 one in 10, -22.9.
**To say beside it:** without its 5 best falls it is 0.33 % net (0.42), not told from 0; and it must be done within two hours.

**B26, it comes back when the market is already shaken: NOT BROKEN on these moments, WEAKER as a fact: moments nobody had used do not show it** (`fall_shaken.py`)
| Since 2022, next 24 h, % | More shaken | Less | Gap (errors) |
|---|---|---|---|
| Claimed | 3.47, 39 | -0.08, 70 | 3.55 |
| Mine | 3.47 (0.74), 31 of 39 up | -0.08 (0.57), 41 of 70 | 3.55 (3.8) |
| One vote an episode (10 days) | 3.18, 24 | -0.31, 39 | 3.49 (3.4) |
| First moment of an episode; the later ones | 2.07; 4.26 | -0.66; 0.49 | 2.72 (2.2); 3.77 (3.1) |
| **Coins of the time, dead in** | 3.08, 39 | -0.16, 68 | **3.24 (3.2)** |
| Kraken's mark, an hour late | 3.28, 37 | 0.13, 66 | 3.15 (3.3) |

- **Not the size of the fall:** agitation's link 0.28 (3.0) stays 0.29 (3.2) once depth is taken out, 0.27 (2.9) with the last 4 hours and the market's month too. The same split on depth gives 0.54 (0.4), on the last day's swing alone 2.04 (1.3).
- **Not luck of 27 looks, on these moments:** states dealt again by episode never do as well in 20,000; the best of 27, 0.1 of 100.
- **2018-21 is thin:** 0.66 (0.4) cut at the middle one, though the link is the same (0.28, 2.6); on the coins of the time 3.08 (1.7).
- **Room: the size hangs on "24 hours over 30 days".** Nine measures (12, 24, 48 h over 15, 30, 60 days), since 2022: 0.3 to 3.6, middle 1.3 (1.3 errors); 12 h over any: 0.3 to 1.1. Above 0 in 17 of 18.
- **Costs of those hours:** more shaken, buying 14.4 bps against 10.9 for the year (x 1.32), selling 11.2 against 10.7; less shaken 11.2 and 10.3. About 0.26 % in and out for the shaken ones: it changes nothing.

| Moments not used before | More shaken | Less | Gap (errors) |
|---|---|---|---|
| Places 26 to 75 of the time, since 2022 (mostly the same hours) | 3.46, 37 | 1.41, 64 | 2.05 (1.6) |
| Of them, over 48 h from any design moment | 1.06, 5 | 2.43, 8 | -1.38 (-0.7) |
| Falls of half of the coins, over 48 h from any design moment, 2018 to 2026 | 2.95, 23 | 1.41, 41 | 1.55 (1.5) |
| Kraken 2016 to 2017, its own middle | 4.12, 8 | 7.02, 8 | -2.90 (-0.8) |

**To say beside it:** since 2022 the shaken falls gain and the others do not, whatever the coins; but the size was found on these very moments, with the one measure that shows it best, and on some 90 new ones (13, 64 and 16; the first two may share some) the gap is not told from 0.

**B26, when must the market be shaken?** (`fall_shaken_when.py`; the cut each time at the middle one of all earlier moments; gap more less less, %, errors)
| State read | Today's 24: 2018-21; since 2022 | Coins of the time: 2018-21; since 2022 |
|---|---|---|
| **At the sign, over the 24 h of the fall** | 0.66 (0.4); **3.55 (3.8)** | **3.08 (1.7); 3.24 (3.2)** |
| 24 h earlier | 1.69 (1.1); 1.12 (1.2) | 0.29 (0.2); 1.84 (1.9) |
| 3 days earlier | -1.57 (-0.9); 2.44 (2.6) | -0.65 (-0.3); 2.14 (2.3) |
| 7 days earlier | -1.87 (-1.0); 1.36 (1.4) | 0.36 (0.2); 1.32 (1.4) |

Only the reading at the sign goes the same way in both periods, on both sets of coins; its link is 0.28 in all four. Coins of the time, quiet 3 days before but shaken at the sign: 3.55 (17 moments) and 2.60 (11); shaken before but no longer at the sign: -0.85 and 0.81.
Coins of the time by year, the gap: 2019 **-1.70**, 2020 5.01, 2021 4.53, 2022 3.36, 2023 2.91, 2024 4.30, 2025 3.22, 2026 1.37: 7 years of 8.
**So "already shaken" is the wrong word:** what counts is how violent the 24 hours of the fall are beside the month, hour by hour, not that the market was shaken before.

## 15. B29, the bot's bets against the last day on shaken days
**HOLDS MORE WEAKLY.** The figure is made again and is above 0 every year, but it needs "the day" to be the MARKET's day, and the gap between the two sides is not told from 0.
Two counts. `fact_sides.py`, figured before reading the author's code: each bet beside ITS OWN coin's last day. `fact_sides2.py`, after reading it: each strategy's net side beside the AVERAGE coin's last day, which is what the fact means. Shaken days: 351 since 2022 (theirs 348).
| Bps a unit held a day, before costs (error by day) | All since 2022 | 2022 | 2023 | 2024 | 2025 | 2026 | One vote a day | One vote, 2025-26 |
|---|---|---|---|---|---|---|---|---|
| Claimed, against (by money, error by week) | 72 (17) | 94 | 80 | 46 | 99 | 33 | | |
| **Against the market's day** | **74 (25; by week 18)** | 70 | 92 | 69 | 84 | 44 | **81 (37)** | 52 (33) |
| Claimed, follow | 52 (25) | 19 | 40 | 186 | -13 | 17 | | |
| **Follow the market's day** | **47 (26)** | 32 | 35 | 150 | 5 | -4 | **8 (21)** | 1 (34) |
| Against each coin's own day | 50 (22) | 58 | 74 | 39 | 57 | 12 | 32 (19) | 11 (28) |
| Follow each coin's own day | 65 (25) | 44 | 42 | 176 | 28 | 23 | 15 (19) | 22 (29) |

Against less follows, the market's day: by money 27 (43), one vote a day 69 (51). The bets against, year by year, pass 2 errors in 2023 (3.2) and barely in 2025 (2.0).

**After costs** (each coin's and year's own, 82 % of the trades) **and funding**, market's day: against **64 (26)** a unit held; by year 61, 80, 59, 76, 36. Follow **33 (26)**; 18, 17, 133, -5, -15. At Kraken's mark 62 and 32.

**Two factors** at the bot's 20 % worst-fall size (9.47), last trade:
| | Since 2022: net bps a dollar x % traded a day = % a day (error) | From 2025 |
|---|---|---|
| **Against, shaken days** | 71.3 x 7.3 = **0.052 (0.021)** | 66.1 x 7.0 = **0.046 (0.027)** |
| **Follow, shaken days** | 32.2 x 8.3 = **0.027 (0.021)** | -10.2 x 7.5 = **-0.008 (0.033)** |
| The whole bot, all days | 19.8 x 58.0 = 0.115 | 7.3 x 61.7 = 0.045 |

The whole bot is the study's figure to the digit. At the mark (size 9.14) 19.1 x 56.0 = 0.107 and 6.8 x 59.5 = 0.040; against 0.048 and 0.042, follow 0.026 and -0.006.
From 2025 the bets against on shaken days are the whole of the bot's gain, on 7 % of the account traded a day out of 62.

**What moves it** (market's day, by money; one vote a day)
| | Against | Follow |
|---|---|---|
| Highest fifth | 74 (25); 81 (37) | 47 (26); 8 (21) |
| Highest quarter | 78 (22); 77 (31) | 35 (23); 1 (18) |
| Highest third | 69 (18); 62 (25) | 38 (20); 8 (15) |
| **Without its 10 best days** | **23 (21); 20 (21)** | -13 (20); -27 (19) |
| The other days | 15 (9); 2 (8) | 22 (8); 25 (9) |

**To say beside it:** 10 days of 337 make two thirds of it, and beside each coin's own day the order turns round (50 against 65 by money).
Rule for the trades: one that opens is charged to the bet after it, one that closes to the bet before, half each between two. The first day of each 4-month window has no line, as everywhere in the replay. 2018-21 not rebuilt.

## 16. A38, the rise that holds falls behind in the hard years
**HOLDS MORE WEAKLY.** On its exact definition the split by kind of year is there; the hard side rests on 2026, a stricter "new high" loses it, and places 51 to 100 show the opposite.
Two counts. `fact_high.py`, before reading `failed_rise/`: a high is new when none came in the 20 days before. `fact_high2.py`, after: none in the 3 days before, as there; stocks, funds and metals out (my first lists of 2026 held some: my fault, put right in both lines below).
**When the 5 days begin:** at the close of the third day after the high, when the holding is known. Same in its author's code: no look ahead.
| Own part over 5 days, bps (error) | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Hard three | Six others |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Claimed (920 days) | 233 | 179 | 179 | 75 | -85 | -24 | 68 | -67 | -294 | -150 (68) | 97 (37) |
| **Mine, its definition (927 days)** | 233 | 183 | 159 | 69 | **-16** | -17 | 70 | -90 | -282 | **-128 (62)** | **93 (40)** |
| Mine, none in 20 days (472) | 217 | 64 | -30 | -151 | 65 | 78 | -8 | 38 | -238 | -57 (101) | -5 (54) |

No hard year alone passes 2 errors (0.2, 0.9, 1.9).
| What moves it | Hard three | Six others |
|---|---|---|
| Without the 10 best and the 10 worst days | -128 (42) | 65 (35) |
| Without its 10 worst; without their 10 best | 3 (50) | 28 (38) |
| Hard years without 2026 | -51 (59) | |
| One day later | -87 (78) | 50 (41) |
| **Places 51 to 100** (from 2020) | **189 (131)** | -21 (55) |
| Places 1 to 25; 26 to 50 | -111 (65); -118 (84) | 192 (45); -51 (66) |
| A high of 10 days; of 40 days | -43 (51); -121 (67) | 51 (35); 138 (50) |
| None in 5, 10 days before; every high | -113 (73), -84 (86); -188 (82) | 116 (46), 86 (51); 81 (48) |
| 75 neighbours, middle (2 errors in 11; in 27 of 100) | -74 | 80 |

**Against the same day's coin with the nearest 20-day gain and no new high:** the high less the like: hard -45 (92), others 119 (54). Many highs have no close like (middle gap 4.9 points); with the 937 cases of 2,227 within 5 points: hard -137 (100), others 142 (73). So the good years' half is the high and not strength; the hard years' half is not told from strength.
**Could the split by year be luck?** Blocks of 14 days dealt among the years 10,000 times: a gap as large as 227 bps for SOME three years of nine, named afterwards: **4.5 of 100**; for these three named beforehand 0.1. The years differ more than by luck (3.2 of 100). It was also one of 180 cells looked at.
**To say beside it:** the solid half is the other one: in good years the 25 largest coins' new highs go on (+192, 4.3 errors). In the hard years, take 2026 out and nothing is told from 0.

**The same fault looked for in parts 12 to 14** (stocks, funds, metals and oil on the lists of the coins of the time): two oil contracts (CL, BZ) were among the 25 of 2026-Q3, none before. Taken out and everything rerun (`not_coins.json`): F1 and F4 the same to the digit; A23 on the coins of the time 1.02 becomes 1.03 (0.49), B19 1.14 becomes 1.12 (0.46), B26's gap 3.24 becomes 3.25 (3.2 errors). No answer changes. The `.json` files are the cleaned ones; the tables of parts 13 and 14 keep the first figures.
**The other folders' lists** (names searched in their code and committed lists at `df0fb77178c`): stocks, metals and oil are among Binance's 60 most traded perpetuals from 2026-04 only (XAU, XAG; then TSLA, CRCL, INTC, MSTR, CL, BZ, EWY; in 2026-08 also SNDK, MU, QQQ, NVDA). Binance SPOT has none, so `cells/` and `falls/fight.py` (spot) are clean; `moving/` ends in 2024; `failed_rise/`, `falls/wait/stay.py` and `later/time_coins.py` name them out. Touched: the MONTHLY lists read through `later/held/held.py` (`held/`, `double/`): its list of names lacks SNDK, MU and QQQ, 3 of 60 in the one month 2026-08.

## 17. C16, what a cheaper place is worth to the bot (table 2, last line)
**HOLDS.** (`fact_venues.py`; the replay's trades since 2022, each at one morning's price of its coin, fee in, 250 USD; 23 coins the three places have, 91 % of the bot's trades; GRT and XMR left at Kraken's.) Price paid on them 8.0, 5.2, 6.5 bps, as claimed.
| % of the account a day | Hyperliquid | Deribit |
|---|---|---|
| Claimed | +0.015 | +0.007 |
| **At the 20 % worst-fall size (9.47)** | **+0.0144 (5.3 points a year)** | **+0.0074 (2.7)** |
| 2022, 23, 24, 25, 26 | 0.010, 0.016, 0.015, 0.014, 0.018 | 0.005, 0.009, 0.008, 0.007, 0.009 |
| 2025-26 | +0.016 | +0.008 |
| **At the live size (6.25)** | **+0.0095 (3.5 points)** | +0.0049 (1.8) |
| The other place's funding instead of Kraken's | -0.0017 | +0.0006 |
| Together, at 9.47; at 6.25 | +0.013; +0.008 | +0.008; +0.005 |
| **Half the gap, funding in: at 9.47; at 6.25** | **+0.0055 (2.0 points); +0.0036 (1.3)** | +0.0043 (1.6); +0.0028 (1.0) |

**To say beside it:** of Hyperliquid's 0.0144 only 0.0026 is its published fee; the rest is one thin morning's order books (ATOM alone 17 %). Deribit's is all its fee: smaller, surer. These are the replay's 76 strategies on the 25 research coins, not the 15 that trade today.

## 18. C15 and C16's table 1: what the price of a trade kills
**C15 HOLDS. C16's table 1 HOLDS for the lines rebuilt; its two lines on the 106 effects are NOT CHECKED** (their positions are outside git). (`fact_cost.py`, `minute_fetch.py`; 2022-01 to 2026-08, first minute of the hour on file for 99.9 % of the coin-hours.) Learning's positions are its author's file: what is mine is the account, the costs, the minute and the mix, not the model.

| % of the account a day at Kraken's own / 8 / 5 / 2 bps a side | Claimed | Mine |
|---|---|---|
| Learning in agitation, at the signal's price | 0.11, 0.19, 0.27, 0.35 | 0.108, 0.191, 0.269, 0.347 (0.07) |
| Learning, all states | -0.30, 0.01, 0.19, 0.38 | -0.297, 0.006, 0.194, 0.382 (0.09) |
| The whole bot | 0.115, 0.132, 0.150, 0.167 | the same (0.03) |
| Bot hourly, own / 5 / 2 | 0.025, 0.042, 0.051 | the same (0.014) |
| Bot daily and 4-hour, own / 5 / 2 | 0.090, 0.108, 0.117 | the same (0.029) |
| **Learning in agitation, a minute late at the mark**, own / 5 | 0.05, 0.21 | **0.049, 0.210 (0.07)** |
| Its Sharpe at once, a minute late: own; 5 | 0.74, 0.33; 1.84, 1.44 | 0.74, 0.34; 1.84, 1.45 |
| Held with the bot, a minute late, Sharpe gained: own / 8 / 6.5 / 5 | -0.29, -0.07, +0.02, +0.12 | -0.27, -0.05, +0.04, +0.13 |

Before costs, bps a dollar: learning in agitation 15.3 (2.6), all states 8.1 (1.4), bot hourly 19.6 (4.9), daily and 4-hour 41.9 (9.9); the years are the same as claimed.

| Learning in agitation, a minute late, % a day | Kraken's own | 5 bps |
|---|---|---|
| All | 0.049 | 0.210 |
| Without its 10 best days; 10 best and 10 worst | -0.058; 0.019 | 0.101; 0.176 |
| Without its 3 best months | -0.027 | 0.126 |
| **Without 2024** | -0.019 (0.069) | **0.111 (0.069)** |
| Coins above 0, of 25 | 16 | 23 |

**The mix, "not kept", is near its mark at 5 bps.** The mark is +0.2. The one choice moved: the bot's usual swing counted from 2022 only, and not with its days before, gives +0.18 in place of +0.13 (0.00 at 8 bps, -0.20 at Kraken's own). Neither passes; 2025-26 gives +0.09 in both.

| Small shared falls (own coins of the time, dead in; one hour late) | Before cost, bps a dollar: claimed | Mine | Mine, bps an event | Could still be, at 2 errors | Cost of an event |
|---|---|---|---|---|---|
| 2 h (855 events) | 3.2 (2.7) | 2.6 | 5.1 (5.3) | 16 | 23 |
| 4 h (532) | 6.1 (4.6) | 7.4 | 14.9 (8.5) | 32 | 23 |
| 6 h (353) | 8.2 (6.9) | 5.6 | 11.2 (13.7) | 39 | 23 |
| 12 h (177) | 15.1 (15.0) | 12.8 | 25.7 (27.5) | 81 | 23 |

**To say beside it:** "EMPTY" follows the rule written, but only the 2-hour falls are shown to hold less than a trade costs. At 4, 6 and 12 hours the sample is too small to tell nothing from something: write "not shown". And learning at 5 bps, a price Kraken does not give, is more than half 2024 (59 of 100): without that year it is not told from 0.

## 19. F16, our coins against coins that looked the same at the time (`later/choice`)
**HOLDS on its own definition; as "choice of coins + fit", HOLDS MORE WEAKLY.** (`fact_choice.py`, conditions committed before any gap, b0df316aed6; `fact_choice2.py`, written after its first figures.) The engine's coin-days are the author's (0c93ac24a61), taken as given. The match, the gap, the errors and the random sets are mine. 1,000 euros on one coin for a year, daily strategies.

**The match** from my raw volumes and first dates: 432 coin-quarters of ours, as theirs; the same three coins in 425.
| Gap, prices alone (error with coins and quarters redrawn together) | Claimed | Mine |
|---|---|---|
| 2022-24 | 25 (9) | **25.2 (11.9)**; net 21.5 (11.2) |
| 2025-26 | 8 (10) | 8.0 (13.1); net 5.1 (14.2) |
| 2022, 23, 24, 25, 26 | 9, 17, 46, 6, 11 | 9.5, 16.5, 45.6, 5.7, 11.2 |
| One vote a quarter, 2022-24 | | 23.5 (8.8), 10 quarters of 12 above 0 |
| One vote a day, blocks of 30 days, 2022-24 | | 23.6 (7.7) |

| Broken down | 2022-24 | 2025-26 |
|---|---|---|
| Factor 1.5; factor 3 | 25.1; 25.5 | 6.1; 3.4 |
| 1 nearest; 5 nearest (13 of 100 not run by the engine) | 23.9; 23.8 | 3.6; 9.5 |
| Money only (30 of 100 not run) | 20.8 | 17.8 |
| Without ZEC | 26.0 | 2.4 |
| Without our 3 best; 3 best and 3 worst | 19.8; 27.3 | -2.4; 3.6 |
| Without 2024 | 13.2 (11.2) | |
| Without the 10 best days; 10 best and 10 worst | 11.8; 17.8 | |

**Is the method fair? Yes.** 400 random sets of 23 coins the engine ran, each against ITS alike coins: 0.3 on average (spread 12.8); 2.8 of 100 do as well as ours. They hold about 68 coin-quarters each against 384 of ours, so they spread more: this is hard on the claim.
**Is it because ours are still alive? Hardly.** Sets drawn among coins still traded in August 2026 gain 3.0 on their alike coins, not 25. Ours rose more, they did not merely survive (+16 % a quarter more; 13.8 (4.6) left where both rose the same: the author's figures come back). In 2025-26: -1.9 (5.0) left.
**Does it need the fit? Not shown.** Rules fitted to nothing (held above its 20-day mean, its 50-day mean, its price of 30 days ago) give ours 169, 105, 136 more in 2022-24 (errors about 95), 54 to 64 % of what ours bring, against 43 % for the bot. Nothing here asks for a fit on top of the choice; the errors do not exclude one.

**What weakens it: part of the gap could be seen at the time.** My control failed: the 60 coins most traded in late 2021, a list anyone had then, also beat their alike coins (34.5 (5.9)); the first 100 and 150 do not (3.7, -8.9). 18 of our 25 are in that 60. The match reads money over one quarter only; so a second condition, close money over a longer past, for every coin of ours:
| 2022-24 | Prices alone | Net (ours, alike) |
|---|---|---|
| One quarter only (the claim) | 25.2 (11.9) | 21.5 (36, 15) |
| **12 months too, factor 2; 3** | **13.5 (9.7); 14.5 (9.4)** | **11.0 (36, 25); 12.1 (36, 24)** |
| **24 months too, factor 2; 3** | **16.3 (10.3); 17.6 (9.4)** | **13.8 (36, 22); 15.3 (36, 21)** |

None is told from 0; in 2025-26 it is -0.7 to 3.4. **Two limits:** I looked for this after seeing the gap; and only 73 of 100 of the nearest coins by this match were run by the engine (82 in 2025-26), the rest being replaced by the next nearest that was. The missing ones would have to be run to settle it.

**What share of the 2022-24 net gain should be held as flattered** (daily strategies, matched coins, 36 euros): **3 to 6 tenths, 11 to 21 euros; what was open to someone choosing at the time, 15 to 25.** 6 tenths is the claim's own match, 3 to 4 the longer one. One error on the first alone runs from 4 to 8 tenths.
**To say beside it:** in 2025-26 the same coins brought 3 euros net and their alike coins -3: what to expect from here hangs more on those two years than on this share. The hourly and 4-hour strategies, BTC and ETH are not in it.

## 20. Finding 63, the 19 research coins the live bot trades
**HOLDS.** (`live_19.py`, my own rebuilt book; same 76 strategies, own costs, 82 % of the trades, each book at its 20 % worst fall. The 6 out: ONDO, PEPE, SUI, TAO, XMR, ZEC.)
| | 25, claimed | 25, mine | 19, claimed | 19, mine | **25 at the mark** | **19 at the mark** |
|---|---|---|---|---|---|---|
| A year; Sharpe | 47.3; 1.65 | 46.8; 1.64 | 36.0; 1.50 | 35.6; 1.49 | **43.0; 1.59** | **31.8; 1.44** |
| From 2025: a year; Sharpe | ; 0.71 | 14.7; 0.71 | ; 0.36 | 5.5; 0.36 | **12.9; 0.65** | **4.2; 0.31** |
| 2022, 23, 24, 25, 26, % a year | | | | | 41, 39, 120, 24, -2 | 34, 36, 86, 13, -7 |
| Net bps a dollar x accounts a day | | 19.8 x 0.58 | | 18.7 x 0.48 | 19.1 x 0.56 | **18.1 x 0.45 = 0.081 % a day** |
| The same from 2025 | | 7.3 x 0.61 | | 3.9 x 0.52 | 6.8 x 0.59 | **3.3 x 0.49 = 0.016 % a day** |

**The 19 less the 25, at the mark** (error, blocks of 30 days on the same days): -0.025 (0.007) % a day, Sharpe -0.14 (0.07); from 2025 -0.024 (0.010), Sharpe -0.34 (0.15); 2022-24 Sharpe -0.03 (0.08). The errors take each book's size as given.
**To say beside it:** over eight tenths of the gap in % a day is size: a dollar earns almost the same (18.1 against 19.1 bps), but fewer coins fall harder together, so the book must be smaller (7.20 against 9.14). Only since 2025 do the 19 earn less a dollar. Of 5,000 draws of any 19 of the 25, 8 of 100 do as badly (6 since 2025): a low draw, not an odd one. ZEC alone makes 7 of the 11 points. The 5 live coins outside the replay (XLM, SOL, UNI, LINK, SHIB) are not measured here.

## 21. C16's two lines on the 106 effects (positions taken as given)
**HOLDS.** (`fact_effects.py`, my own account on Binance's perpetuals.)
| | Before costs, bps a dollar | Accounts a day | % a day: own cost / 5 / 2 bps | 2025-26, own cost |
|---|---|---|---|---|
| Netted: claimed | 4.4 (0.9) | 2.41 | -0.18 / -0.02 / 0.06 | |
| **Mine** | **4.0 (0.9)** | 2.32 | **-0.178 / -0.022 / 0.048** (0.022) | -0.175 (0.036) |
| Over 24 h: claimed | 13.1 (4.1) | 0.33 | 0.005 / 0.027 / 0.037 | |
| **Mine** | **13.1 (4.1)** | 0.32 | **0.005 / 0.026 / 0.036** (0.013) | -0.010 (0.022) |

**A hidden yes?** 14 other ways, all in the `.json`: averaged over 48, 72, 168 h; orders only when the wanted change is a tenth to a half of a full position; only in learning's state; only the largest positions. **At Kraken's own cost none is above 0 by 2 errors** (best +0.013 (0.012)) and **all 14 are under 0 in 2025-26.** At 5 bps two pass over the whole stretch (large orders only 0.047 (0.019); in learning's state 0.027 (0.009)), at a price Kraken does not give.
**To say beside it:** before any cost 2026 gives 0.1 and -0.7 bps: here it is no longer the cost.

## 22. Finding 65, variant 14: the book of six true ideas
**HOLDS.** (`fact_book14.py`. Yahoo refused my requests, so the six lines' daily gains after 9 bps are the author's; the book, its scales and the ceiling are mine. The costs of Kraken's own contracts, version (b), are not checked.)
| Sharpe to 2021, 9 bps a side | From 1993 (error 0.19) | From 1996 | From 2004 |
|---|---|---|---|
| Claimed | 0.54 | 0.69 | 0.47 |
| **Mine, as frozen** (no netting, no timing rules) | **0.61** | **0.69** | **0.52** |
| Scale never over 8 | 0.67 | 0.69 | 0.52 |
| **Best weights read afterwards: a ceiling nobody could have had** | **0.85** | **0.79** | **0.65** |

**The defect of 1994 is there:** the short-fall line's scale reaches 21.8 on 23 March 1994 (2.8 usually); two of the three worst days are 29 and 30 March (-11.0, -7.8 %). My first figure is 0.07 above theirs; from 1996 the two are equal, from 2004 mine is 0.05 above: small differences of build I did not trace. Correcting it does not change the answer.
**A hidden yes?** Without any one line 0.61 to 0.70; trend and winter alone 0.73, 0.68, 0.57. The ceiling itself is under the 0.86 asked.
**To say beside it:** an error of 0.19 means a true 0.86 is not excluded by the 0.57 alone (1.5 errors); the ceiling is the stronger argument.

## 23. Findings 66 and 67 (C17, C18): Kraken by seconds, and waiting orders on Kraken
**Both HOLD.** (`seconds_fetch.py`, `fact_seconds.py`, conditions written before; `fact_seconds2.py`.) Raw order events and trades of Kraken Futures, Binance's perpetual trades, my own order book: CRV, all 36 windows of an hour; ETH, 12 windows of ten minutes of their 36. The windows are theirs. My book holds the right best price for 99.5 (CRV) and 99.6 (ETH) of 100 trades.

| C17, Kraken behind Binance | CRV claimed | CRV mine | ETH claimed | ETH mine |
|---|---|---|---|---|
| Clock shift: middle; smallest, largest | 0.1; -0.1, 0.2 s | 0.1; -0.1, 0.2 | 0.1; 0.0, 0.1 | 0.1; 0.0, 0.1 |
| Share of a 10 bps move done after 0.5 s, 2 s | 95, 95 of 100 | **80, 80** (1,173 moves) | 100, 103 | 101, 103 (46) |

CRV: 80 where they have 95: I count every move of the windows, from the price 30 s before; they draw some and take out the usual distance. The share does not grow from 0.5 to 5 s: what is missing is not late, it never comes.
**A hidden yes?** They looked after drawn moves only. I looked at every second: when Binance's price stands 0, 5, 10, 15, 20 or 30 bps beyond the price to be paid on Kraken 2 s later, take it, out after 10, 60 or 300 s. **CRV: 18 of 18 lose, -13.6 to -20.7 bps, all by about 4 errors or more.** ETH: 5 of the 6 that occur lose (-4.0 to -12.8); the sixth, +9.2 (4.7), is 7 cases.

| C18, bps a round, all fees (error; rounds) | Claimed | Mine, fills proven | Mine, always FIRST in the queue | The same, no fee |
|---|---|---|---|---|
| CRV, 6 bps each side | -13.4 (0.9) | **-13.6 (0.8; 883)** | -13.1 (0.8) | -7.3 (0.7) |
| CRV, 3 bps; 12 bps | -14.1 (0.8); -12.5 (1.2) | -14.2 (0.7); -12.3 (1.1) | -13.5 (0.7); -12.4 (1.1) | -8.0; -6.2 |
| ETH, 6 bps | -7.0 (1.4) | -9.4 (3.1; 9 rounds) | the same | -3.3 (2.8) |
| ETH, 3 bps | -8.6 (0.9) | -11.6 (1.8; 66) | -11.8 (1.8) | -5.9 (1.8) |

**A hidden yes?** Their fear was the fills they could not prove. First in the queue, more than anyone can have, still loses, and on CRV with no fee at all.
**To say beside it:** C17: four coins; a thin contract nobody watches is not excluded. C18: one rule (one second late, one unit, out at market after 60 s); it does not judge a professional next to the engine. On ETH 9 rounds prove little at 6 bps.

## 24. Finding 64 (B35): forced sales are seen in the shared falls, but the return does not grow with them
**HOLDS.** (`forced_fetch.py`, `fact_forced.py`; conditions written before, except the line "all three", added after reading the three gauges alone.) My own 192 falls, my own reading of Bitfinex's and Kraken Futures' records; 158 falls can be read, as theirs.

| | Claimed | Mine |
|---|---|---|
| Closed by force, of 100 traded, Kraken: all days; shared fall | 0.65; 1.63 | 0.60; 1.39 |
| The same, Bitfinex, shared fall | 0.61 | 0.45 |
| **Link with the next 24 h, same size and agitation** | **-0.06** | **-0.04** (as large by luck 56 of 100) |
| To 2021; since 2022 | 0.00; -0.07 | -0.05; -0.03 |
| First 4 hours | -0.04 | -0.03 |
| Third with least forced, next 24 h (error) | +1.25 % (0.71) | +1.57 % (0.66) |
| Third with most forced | +2.00 % (0.99) | +1.93 % (0.89) |
| Size of the fall alone | 0.10 (luck 21) | 0.09 (luck 24) |

**A hidden yes?** Looked for where they had not:

| Gauge | Link, same size and agitation | As large by luck | Falls |
|---|---|---|---|
| **Open positions gone on Binance in the 24 h (new, the largest place)** | -0.08 | 74 of 100 | 134 |
| Kraken alone | -0.12 | 87 | 146 |
| Bitfinex alone; since 2022 | +0.06; +0.10 | 21; 13 | 155; 109 |
| All three together | -0.05 | 57 | 134 |

Bitfinex since 2022 is the best a yes can show, and it is one of 30 links read: luck.
**To say beside it:** the error of a link is about 0.08 and the gauges agree badly (0.42, 0.23, 0.09), so a true link up to about 0.15 could hide, as they say. Positions gone counts those closed in fear as well as by force. "No reason known" is right; "forced sales are not the reason" is not shown: nearly every fall has some.

## 25. Fact C20: Kraken Futures' books empty for one to two minutes at 22:00 UTC since June 2026
**HOLDS.** (`fact_evening.py`, conditions and draw written before.) Raw order events, my own book, evenings I drew: 8 from 12 June to 30 August 2026, 4 in April and May (all four fell in May), and 21:00 UTC on 4 of the 8. Eight coins: ADA DOT LINK ATOM GRT CRV UNI FIL. All 128 stretches read whole.

| 250 USD, bps a side, fee in, middle case | 1 min before | 5 s | 20 s | 40 s | 60 s | 120 s | 180 s | Evenings twice as dear at 20 s |
|---|---|---|---|---|---|---|---|---|
| Claimed since June (7 coins) | 10.0 | 31.5 | 31.3 | 27.5 | 21.9 | 11.2 | | 19 of 20 |
| **Mine, since 12 June** | **9.4** | **27.9** | **26.5** | 23.8 | 22.4 | 10.8 | 10.4 | **8 of 8** |
| Mine, May | 10.4 | 12.3 | 16.0 | 11.6 | 14.7 | 11.1 | 10.8 | 0 of 4 |
| Mine, 21:00 UTC, same evenings | 8.4 | 8.9 | 8.6 | 8.6 | 8.7 | 9.0 | 8.8 | 0 of 4 |

- Money waiting within 20 bps of the middle: 72,000 USD a minute before, none 20 s after, 45,000 two minutes after (middle case).
- **A reading that owes nothing to my book, the trades done:** one in ten is over 30.6 bps from the mark in the first minute, 9.3 in the ten minutes before.
- By coin 20 s after: LINK 18, UNI 19, ADA 20, DOT 30, CRV and FIL 33, ATOM 37, GRT 42. Worst single: CRV 99 bps on 26 August. Nothing like the 1,900 of GRT on 24 December.

**To say beside it:** it is a hole of price, not of trading: 250 USD could always be done, for about three times the usual cost. An order nobody touched in 20 minutes is missed by a rebuilt book, so these are a little high. Nothing read after 31 August.

## 26. v28 against v8: is the new portfolio better than the one in place?
**What the figures support: "no difference shown".** The rule was written before 2022-24 was complete (`two_verdict.py`): "switch" or "stay" needs 2 errors at equal swing; v28 leads by 1.0 error.

**Whose days.** 2025-26: my own engine run of the 42 strategies on the bot's 24 coins and prices, netted hour by hour. 2022-24: the author's files (Binance's prices), only the daily trades netted, which is the dearest case. Own costs, Kraken's mark and funding, live size. Errors by coins and quarters redrawn together.

| On 1,000 euros of account, a year | 2022-26 | 2022-24 | 2025-26 | 2022 | 2023 | 2024 | 2025 | 2026 (8 months) |
|---|---|---|---|---|---|---|---|---|
| v8, euros | +227 (111) | +357 (146) | -6 (90) | +20 | +487 | +563 | -9 | -3 |
| v28, euros | +310 (127) | +435 (166) | +85 (130) | +240 | +347 | +717 | +198 | -84 |
| v8, % compounded | +23.8 | +40.5 | -1.5 | +0.8 | +60.1 | +71.7 | -1.8 | -1.2 |
| v28, % compounded | +34.0 | +51.6 | +7.4 | +24.9 | +39.4 | +99.8 | +19.9 | -9.0 |
| v28 less v8, as they are | +83 (58) | +78 (76) | +91 (86) | +220 (79) | -140 (110) | +154 (107) | +206 (73) | -81 (128) |
| **v28 less v8, at v8's swing (x 0.909)** | **+55 (52)** | +39 (69) | +84 (78) | +199 (66) | -172 (94) | +89 (93) | +188 (67) | -74 (118) |

- Without 2022: +16 (61) at equal swing. Without the 10 best days of 1,704: -2; without the 10 best and the 10 worst: +45.
- **Worst fall: v8 19.2 %, v28 18.6 %.** v28's is the smaller in 52 and 45 redraws of 100 (blocks of 30 and 60 days): a draw. v8's: July 2025 to May 2026. v28's: April to October 2023, and 18.3 % from August 2025 to August 2026. The mark takes 2 to 4 euros a year.

**The hole in the author's first "full" files** (`two_holes.py`, `two_holes_before.json`). Five of v28's strategies (12 % of its weight) have no row in 2025-26 on any of the bot's coins nor on about half of the alike ones, though they trade there; a sixth, in both portfolios, has none from May 2026. 2022-24 is whole. It explains the sign of 2026: daily trades netted, v28 makes -92 on my run and -4 without those six; the author's files without them give 0. Not the prices, the netting or the size.

**The claimed line, alike coins** (`fact_two.py`, `fact_two_whole.py`), one cost scale, not netted, equal swing:

| | 2022-26 | 2022-24 | 2025-26 | without 2022 |
|---|---|---|---|---|
| Claimed | +32 (31) | +20 (45) | +55 (28) | +3 (33) |
| Mine, files as they are | +32 (31) | +20 (45) | +55 (28) | +3 (35) |
| **Mine, only coins without a hole** | **+13 (39)** | +15 (42) | **-3 (58)** | -35 (43) |

The code was right, the days were not all there. With only coins without a hole, 2025-26 rests on 33 coin-quarters instead of 138: weak.

**The author's mended files, 06:00 Paris** (73fbf51e37f; 1,058 runs had never been done). My count of rows first: no strategy is missing on a whole window any more. Then the days themselves (`two_mended.py`), theirs against my own run on the bot's coins: the seven strategies' books go together at 0.94 to 1.00, turnover 0.79 to 1.18 of mine, like three that never had a hole. MENDED. Then the line, all coins:

| | 2022-26 | 2022-24 | 2025-26 | without 2022 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| Claimed, alike coins | +18.4 (31) | +17 (43) | +20.3 (34) | -13.4 (33) | +85 | -69 |
| **Mine, alike coins** | **+18.6 (31)** | +18 (44) | **+20.3 (34)** | -13.4 (34) | +85 | -69 |
| Claimed, bot's coins | -12.8 (37) | -20 (50) | +0.4 (50) | -45.0 (42) | +82 | -112 |
| Mine, bot's coins | -12.8 (36) | -20 (50) | +0.4 (51) | -45.0 (40) | +82 | -112 |

**"v28 not shown better on the alike coins" HOLDS.** Other matches +6 to +18. Without the 10 best days -14. Before costs +104 (29) alike, +99 (33) the bot's. The verdict above does not move: it never used the holed days. At the live size their files now give v28 -86 in 2026, daily trades netted, for -92 on my run.

**Before costs v28's lead is real by the rule written before** (`two_bars.py`): +149 (49) at equal swing on the bot's coins, above 0 in 2022-24, 2025-26 and without 2022; +101 (35) on the alike coins without a hole. Costs take about two thirds of it on the bot's coins. The 8 hourly strategies are 28 % of v28's weight, more than half of its trading and about six tenths of its costs: +163 (52) before costs, +65 (54) after, over 2022-26. But cost is not all: in 2026 they lose before costs too (-60 (82)).

| Sentence | What the figures say |
|---|---|
| Switch | Not proven: v28 leads by +55 (52), and by nothing without its 10 best days |
| Stay | Not supported either: v8 leads in 2023 and in 2026 only, by under 2 errors each time, and has made nothing since January 2025 (-6 (90)) |
| No difference shown | Supported. A true lead of v28 up to about 160 euros a year, or of v8 up to about 50, could hide |

**What cannot be said.** Which will earn more from now on: both were chosen knowing these years and these coins, so every level is flattered. That v28 falls less: I said so from the partial files, and it was wrong. That dropping the hourly strategies would help: they were looked at after their loss was seen. Left out: stops, orders above 250 USD, the evening minute of C20.

## 27. What Kraken's evening minute (C20) would cost v8 and v28
**v8 is under the mark set before (0.1 % of the account a year), v28 is over it.** (`two_evening.py`, conditions committed before the count.) Only the hourly strategies can send an order at 22:00 UTC: the bot rescales at midnight only. My engine run, live size, one net order a coin, 2025-01 to 2026-08.

| | v8 (3 hourly) | v28 (8 hourly) |
|---|---|---|
| Net orders a year at 22:00 UTC; evenings with one | 274; 47 of 100 | 1,123; 95 of 100 |
| Money traded then, % of the account a year; share of all it trades | 24; 0.5 of 100 | 106; 0.7 of 100 |
| **Extra cost, % of the account a year, middle case** | **0.04** | **0.19** |
| If every order paid what 9 in 10 stay under (50 bps) | 0.10 | 0.43 |
| Order: middle; 9 in 10 under; largest, % of the account | 0.007; 0.25; 1.2 | 0.005; 0.29; 0.63 |
| Largest order at the worst cost I read (99 bps); at GRT's 1,900 of 24 December | 0.012 %; 0.23 % | 0.006 %; 0.12 % |

All 24 coins; most money on ETH, TRX, LINK for v8, on TRX, BTC, SHIB for v28. The hour is not a busy one: 1 to 2 of 100 of the hourly strategies' money, where an even spread gives 4.
**To say beside it:** the extra (17 bps a side in the middle case) is that of 250 USD on 8 coins and 8 evenings since June 2026, laid on 20 months of trades as if it had always been there. By C20 the cost is back near normal two minutes later.

**The positions**, bar by bar, are in `two_positions.csv.gz` (425,689 rows, a row where a strategy trades; read the header of `two_positions.py` first: before any weight, and a window's restart is flagged).

## 28. F16's settling run: our coins against alike ones once the money of the year before is close too
**HOLDS.** (`fact_choice3.py`, conditions written before the full rows.) The engine's coin-days are the author's (8ef3f867b20), taken as given; the match, the line and the errors (coins and quarters redrawn together) are mine.
- **Rows first.** The first files lacked about one nearest coin in eight; with the author's added file none is missing: 753 coin-quarters needed, 753 there. The quarters add up from the days (largest gap 0.000001). Three are idle by the engine's rule (too young) and count as 0.
- **The match:** the same coins as theirs in 426 of our 432 coin-quarters (12 months), 422 (24 months).

| Ours less alike, net euros a year on 1,000 (error) | 2022-24 | 2025-26 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Claimed, 12 months | 17.1 (9.5) | 1.9 (15.0) | 6 | 11 | 32 |
| **Mine, 12 months** | **16.8 (9.9)** | **1.9 (16.0)** | 5 (11) | 11 (15) | 32 (17) |
| Claimed, 24 months | 8.8 (9.9) | -4.0 (13.8) | 2 | 2 | 20 |
| **Mine, 24 months** | **9.5 (10.3)** | **-4.0 (13.6)** | 3 (12) | 2 (14) | 21 (20) |
| Claimed, first match, same coin-quarters | 22.4 (11.9) | 2.3 (14.0) | | | |
| Mine | 22.4 (11.5) | 2.3 (14.6) | | | |

Broken down, 12 months, 2022-24: without 2024, 8 (10); without ZEC 18 (10); without our 3 best 10 (10); without the 3 best and the 3 worst 16 (9). Before costs 19.4 (9.5): 2.0 errors, at the line. None tells it from 0 net.
Part 19 gave 11 to 14 on 73 of 100 of the nearest coins: the missing ones moved it by a few euros, not the reading.
**To say beside it:** "the longer the look, the smaller what is left" (22, 17, 9) is a direction: each step is well inside one error. And "not shown" is not "nothing": a true advantage of 20 a year would mostly go unseen here.

## 29. Finding 76: v28's honest figure read records with holes
**HOLDS, to the figure.** (`whole_own.py`; conditions committed before any gain, f272475f58e; my figure committed before the author's days were opened, e8638868fb4.) I ran all 1,340 missing coin-windows of the held strategies myself, in the windows held, and weighted with my own code.

| Holes, of 100 coin-windows asked | Hourly | 4-hour | Daily |
|---|---|---|---|
| 2018-21, claimed; mine | 28; 28.0 | 8; 8.2 | 3; 2.5 |
| From 2022, claimed; mine | 43; 43.5 | 14; 13.8 | 2; 1.9 |

- **The way in is right.** Windows already in a record, run again: gap 0. My committed side against `honest.daily.csv.gz`: 67.6 %, size 9.23, Sharpe 2.12, the same; largest gap on a day 0.000006 (I had asked for 0.000001: not met, of no effect).
- **My days against the author's**, 13 hourly and 4-hour strategies, 140,631 coin-days: all there on both sides, equal to their rounding.

| Same strategies, same weights | Records as they were | Whole | Claimed, whole |
|---|---|---|---|
| **% a year at a 20 % worst fall, engine's costs** | 67.6 | **36.5** | 36.5 |
| Size that gives that fall | 9.23 | 5.55 | 5.6 |
| Sharpe 2018-26; 2025-26 | 2.12; 0.51 | 1.94; -0.09 | 1.94; -0.09 |
| Own costs, Sharpe 2022-26; 2025-26 | 1.82; 0.94 | 1.76; 0.60 | 1.76; 0.60 |
| Own costs, % a year at a 20 % worst fall | 101.0 | 84.7 | not given |

**Why half the yearly figure for 0.18 of Sharpe.** The average day hardly changes (1.63 to 1.61 bps). The worst fall does: July 2025 to August 2026 in place of April to October 2023, and three quarters of it (284 of 381 bps, unscaled) is the hourly strategies'. The rule sizes the book so that its worst fall is 20 %, so the size goes from 9.2 to 5.6. Whole records at the old size give 65.3 % a year, with a fall of 31.6 %: 29 of the 31 points lost are the size.
**For the operator:** "The strategies earn almost as much a day as we thought, but with the missing results in, their worst losing stretch is more than half as deep again, so the same accepted loss allows a position 40 % smaller, and the yearly figure falls with it."

**To say beside it.** (1) A figure tied to ONE worst fall is a noisy one: days redrawn in blocks of 60, the whole records give 20 to 92 % a year (5 to 95 of 100), the holed ones 27 to 119; but on the same redraws the whole one is the lower in 99 of 100. (2) At own costs the fall is smaller, 101 to 85. (3) Same strategies, same weights: whether the same would be CHOSEN on whole records is step (b), not here.

**Test 3 (v28 against v8, 23 December): the deduction holds.** My rule on the joined prices: 5,306 coin-windows to 2021 and 13,540 from 2022 would run, none is refused for want of dates: the author's counts. And my own run of the 42 strategies in 2025-26 has 5,040 of 5,040.
- **But the tool's guard would not see such a hole.** `path_to_live.py`, `choice`, asks only that each strategy has ANY row on each coin. The nine coins' missing windows would pass it.
- The one doubt left (2026 hours of XLM, UNI, LINK, SHIB, SOL, fetched the day before) could move 2026 by at most 1.8 % of the account for v28 and 0.7 % for v8, both upwards. Test 3's record gives v28 -7.9 % and v8 -1.1 % for 2026: a book without its hourly losses would not show that.

## 30. v8's own final test, read again on whole records
**HOLDS: v8 passes December's five checks with every missing window in.** (`v8_final.py`; conditions df327b75a82 and reading 3bb032dc4de committed before any new window was read.)

1. **December's figures come back from the old records with my code:** the five, largest gap 0.000000000000001.
2. **The holes:** 1,766 coin-windows asked by my rule, 163 absent, 40 of them in 2026: the author's counts. I ran all 163 myself: 162 run, XLM's window 8 of one strategy stops in the engine for me too (a hole in XLM's prices in early 2018). My 175,214 bars and the author's: the same windows, no gap.
3. **The five checks:**

| | Line | December | Whole, claimed | **Whole, mine** | Mine, own costs and funding |
|---|---|---|---|---|---|
| Sharpe | above 0 | 1.479 | 1.496 | **1.496** (0.34) | 1.437 |
| Less holding's | above 0 | 1.104 | 1.101 | **1.101** | 1.042 |
| Lowest, one window out | above 0 | 1.376 | 1.396 | **1.396** | 1.331 |
| Calmar | above 0.75 | 1.312 | 1.362 | **1.362** | 1.245 |
| Trades a day | 0.01 | 1.42 | 1.51 | **1.511** | |

Without any one of the 7 coins it still passes (Sharpe 1.35 to 1.51, Calmar 1.04 to 1.56). DASH and FET have no measured cost: the engine's kept.

4. **The pass line is December's, unchanged.** `rule.yaml` was last changed on 30 November; the file at the commit named by the test equals today's; the test's record of 2 December 22:23 UTC, before any run, already holds the strategies, weights and coins, and names step 6's checks. The same five thresholds are in its result.

5. **What the test does not see.** The five checks are read over 2017 to 2026 as one block. From January 2025 alone, whole records: Sharpe -0.03, -0.2 % a year (error 5), Calmar -0.04. By year 2025 +3.5 %, 2026 -5.9 % (December showed -3.1); the hourly strategies in 2026: Sharpe -2.5, absent in December.
- **v8 could have lost 16 % on these coins since January 2025 and the test would still pass;** Calmar is the first to fail, just beyond.
- Is a stretch like this one normal for it? Drawn from its days to 2024 (blocks of 60), 20 months as poor come 2 times in 100; but one of the four whole stretches of that length before it made nothing either (-0.5 % a year), and then it recovered.

**For someone whose v8 has made nothing since January 2025:** "The test says that v8's long record, on coins it was not chosen on, is real and was not made by the missing results; it does not say that v8 still works, because most of that record is older than 2025, on these coins too it has made nothing since, and the test would have passed even with a 16 % loss over those months."

**To say beside it:** these coins were new to v8 in December, no longer now. Same prices as December (Kraken spot, not the futures it trades), no stop, no account limit.
**Files opened:** the test's record and `report.md` in `final_tests/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB`; the 15 strategies' records under that name (last bar checked: none after 31 August); the plans' configs; `kraken_<the 7 coins>USD` 1h, 4h, 1d; the author's `later/final_v8`; `rule.yaml` and the test's first record on GitHub. Not opened: days after 31 August, ICP, CVX, QNT, MANA.

## 31. Finding 82: on whole records, today's rules do not choose v28
**HOLDS: the same 33 strategies.** (`choice_again.py`; conditions committed before any choice, 6c10d1243f0.) My own reading of the days, boxes, evidence, links, integer programs and weights. Whole records: the 215 made again in full by other machines (212 of the 283 candidates), the rest as committed; none of the author's filled ones.

| | Committed records | Whole records |
|---|---|---|
| Admitted, of 283: theirs; mine | 226; 226 | 222; 222 |
| Chosen: theirs; mine, solved to optimality | 36; 36 | 33; 33 |
| The same strategies, twins counted as one | **36 of 36: v28** | **33 of 33** |
| Largest gap of weight | 0.00005 | 0.00006 |

**Twins, not known before.** 22 of the 283 candidates are another candidate under a second name: the same gain on every day (16 groups on the committed records). By name, my committed choice differs from v28 by 2, my whole one from theirs by 2: all twins, with exactly the same score. So my condition "36 exactly" is met only with twins counted as one.
- The rule's last tie, "then the first by key", is NOT applied: in the three groups v28 draws from, it holds the second name each time. The term that carries it (0.000000001 a rank) is far below the solver's own tolerance (1 in 10,000 of the score). Harmless on these coins, where twins earn the same; a fault in shared code all the same.

**The reasons (3).** Right as stated, but one of the 12 who leave and one of the 9 who enter are twins: **11 leave, 8 enter.**
- Two are shown to lose, both hourly, in falling calm: t -5.6 and -3.3. The same figures.
- The nine others are still admitted, and each is the same bet as one now held (link 0.61 to 0.97). **But they were already the same bet on the committed records** (each had a link of 0.6 or more with one of them there too): nothing was learned about them. They go because the set was solved anew.
- What did change: 189 pairs became the same bet with the missing days in, 36 stopped being so. That is why the largest set falls from 36 to 33.

**Clear gap or near tie? (4) Both, one for each step of the rule.**

| On whole records | Strategies | Score of the tie-break (lower wins) | Separate sources of gain held |
|---|---|---|---|
| v28 as it is | 36, not allowed: 2 lose, 3 pairs are the same bet | | 12.5 |
| **v28 less 3** (the two, and `beed1e120a65`) | **33: a largest set too** | 82.0 | 12.7 |
| The new choice | 33 | **73.7** (10 % less) | 14.4 |

- **On the rule's first aim, the most distinct bets: a tie.** v28 less three strategies does as well as anything.
- On its second, "move together least": the new choice wins by 10 %, beyond the 2 % I had set for a near tie. It wins by having fewer pairs that share a box (356 for 392), not by weaker links (0.21 on average in both).
- **The names are fragile.** Leaving one window of 32 out of the committed records changes 3 to 11 of v28's members (nine windows tried, middle 5), and none changes the number, 36. The missing days changed 11: as many as the most fragile window, more than the usual one.
- v28 and the new choice, as daily gains on the same whole records: link 0.97.

**Step 5's answers.** The remade records turn seven candidates to "confirmed". With those answers 228 are admitted, still 33 chosen, 31 of them the same.

**To say beside it:** "not chosen" is true and means little for eight of the eleven. What it says of v28 is narrow and solid: **three of its strategies would not be there** on whole records, two hourly ones because they are shown to lose, one 4-hour one because it repeats others. Nothing here compares gains, and no portfolio is proposed: these are the years everything was chosen on.

## 32. Finding 83: v28 against v8 on whole records (test 3)
**The figures HOLD; what they are called does not.** (`test3_again.py`, conditions committed before any figure, 56b8efce7d2: my own sizing, measured costs, whole units and lead.) Points a year, error by days in brackets.

| Lead of v28 on v8 | All, 2016-26 | From 2022, sized again there | 2023-26 | v28, % a year | v8, % a year |
|---|---|---|---|---|---|
| Finding 83, "whole" | +7.4 (3.1) | +5.3 (4.8) | +0.7 (5.3) | 59.5 | 48.1 |
| Mine, on the same days | +7.1 (3.1) | +5.2 (4.8) | +0.5 (5.3) | 58.9 | 48.1 |
| **Mine, 2025-26 on the bot's prices (my engine run)** | **+9.5 (3.2)** | **+8.1 (4.9)** | **+2.0 (5.4)** | **63.5** | **48.7** |
| December's test 3 | +9.5 (3.2) | | | 63.6 | 48.7 |

**Why 59.5 for 63.6: neither the holes nor the costs. The prices, through the size.**
- Its days from 2022 are `later/two`'s, on BINANCE's perpetual prices; December's test 3 was on the joined prices, the ones the bot decides on. `pull/tests.py` calls them joined: a slip.
- On those prices v28's worst fall (July 2025 to August 2026) is deeper, 21.4 against 20.1 % at the factors, so the rule gives it 6 % less money, in every year alike. Its Sharpe hardly moves (2.61 for 2.62). At December's sizes the same days give 63.7 %.
- **December's test 3 had no hole.** At its own sizes, my days give its yearly figures back to 0.1 point in each of the years 2016 to 2021 (whole spot records) and to 0.0 in 2025 and 2026 (my own run), for both portfolios. In 2022 to 2024, where I only have Binance's prices, the gaps are 0.5 to 3.5 points.

**What stays true.** The lead since 2022 is the year 2022: by year +27, -15, +12, +18, -11; 2023-26 is +2.0 (5.4; 6.1 if days are taken by blocks of 30). By the test's own rule (one error, and above 0 since 2022) the answer is BETTER, as in December; at two errors, from 2022 alone, it is not shown: 1.7 errors. Part 26 said the same.

**To say beside it:** "test 3 on whole records" should be withdrawn as a correction of December's figure: +9.5 stands. 2022 to 2024 on the bot's prices for all 42 strategies would close the last gap; about 8,500 engine windows, not run. The five newer coins to 2021 are the author's run, taken as given.

## 33. Finding 84, its (3): does earning in the falls to 2021 pick those that earn in the falls since?
**HOLDS as measured; one word is too strong.** (`fall_again.py`, conditions committed before any figure, d4ef4cbd25a.) The 291 whole records by my own reading, 290 read, 124 families, 11 falling stretches to 2021 and 14 since, their list of months. That list made again from my own Binance prices where I have them (74 months from July 2020): link 0.95, 25 falling months in both, 3 only theirs, 2 only mine.

| Link of ranks, falls to 2021 with falls since 2022 | Claimed | Mine |
|---|---|---|
| As it is | +0.78 (0.15) | **+0.78 (0.15)** |
| Market out, one fixed link a strategy | +0.01 (0.20) | **+0.01 (0.20)** |
| Market out by what the strategy HELD each day (mine) | | **+0.70 (0.11)** |

- The first is, as they say, how long a strategy is: its gain in falls goes with what it holds long in them, -0.78 and -0.93. The best in falls are the worst in the other months (-0.71).
- **The third says that "nothing else" does not hold,** by the condition I had written. A fixed link pays these strategies for being out of the market; taking out what they held does not. Looked at after (`fall_again2.py`): most of it is COSTS, which persist at 0.96 (who traded much before trades much now). Before costs +0.42 (0.17) is left: which coins are held against the average one, and the moves inside the day.
- **It is worth nothing as a choice.** The fifth of the strategies best on it to 2021 loses in the falls since: -3.0 points a stretch (1.1), 2 above 0 of 14; all of them -4.0 (1.0).

**To say beside it:** "a past gain in falls tells how long a strategy is, what it pays in costs, and little more; none of it protects." Their limit stands: these records were kept knowing all the years.

## 34. Finding 82, second part: the walk through 24 dates
**HOLDS.** (`walk_again.py`, conditions committed before any figure, ee652f4ba69.) My own code from step 6 on the research records cut at each date to the weights; whole records of the other machines; every program solved to a gap of 0.

| At a 20 % worst fall | % a year | Sharpe | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|---|---|
| Committed records, mine | 67.6 | 2.119 | 2.879 | 1.894 | 0.514 |
| Whole, claimed | 43.6 | 1.957 | 2.85 | 1.71 | -0.02 |
| **Whole, mine** | **43.7** | **1.956** | **2.848** | **1.712** | **-0.021** |
| Same strategies kept, whole (part 29) | 36.5 | 1.939 | 2.839 | 1.763 | -0.094 |

- On the committed records v28's replay comes back at 24 dates of 24, twins as one, and its daily series to 0.000000002.
- On the whole ones, admitted 132.8 and held 29.2 on average, and the number held is theirs at every date. Their names by date are not in git: not compared.

**How far do the figures move between tied choices?** 20 walks each, whole records:

| | Names other than the rule's, a date, of 29 | % a year: lowest, middle, highest | Sharpe | 2025-26 |
|---|---|---|---|---|
| Any largest set, the tie-break drawn | 9 | 36.5, 41.0, 51.0 | 1.88, 1.97, 2.09 | -0.07 to +0.28 |
| Same number and a score within 2 % | 4 | 40.2, 45.4, 48.7 | 1.92, 2.02, 2.10 | -0.12 to +0.18 |

- **The yearly figure is good to about 7 points either way, Sharpe to about 0.1,** from the tie-break alone, before any luck of the market. Say "about 45 % a year, Sharpe about 2", not 43.6.
- **"Choosing again gives back 7 points":** the spread among equal choices (14 points; 8 among near ties) is wider than those 7, so the SIZE of the gain is not told from the luck of the tie-break. The direction is: 39 walks of 40 do better than the strategies kept. But it is one worst fall in place of another: in all 40 the deepest is 2023's, with the strategies kept it is 2025-26's. In Sharpe there is nothing: 1.94 kept, and 6 walks of 40 at or under it.
- The tie-break earns nothing that shows: the rule's own walk is 16th of 21 against any largest set, 5th of 21 against near ties, counted from the lowest.
- 2025-26 stays about 0 whatever is drawn. The days of the drawn walks go with the rule's at 0.98 to 0.99.

**Limits.** In 77 of the 480 near-tie draws the solver found no set in 30 seconds and the rule's own was kept: the second line is a little too narrow. Step 5's answers are the committed ones. Everything was chosen knowing these years.

## 35. Dig 19 `opposites`, written BEFORE its rule and before any number of the pair
(`opposites_lists.py`; `opposites_lists.csv.gz`, `opposites_lists_spot.csv.gz`, `opposites_jumps.json`.) Known already: `later/held/`, 2022-26, eight versions. Nothing here is a result of the pair, of a rule or of the bot.

**My lists.** Each month's first day, September 2020 to August 2026, Binance's dollar perpetuals by dollars traded over the 90 days before, dead ones in, places 1 to 200: 590 coins, 11,129 rows; 25 coins in the thinnest month. On spot, 2018 to 2021: 2 coins in January 2018, 7 in July 2018, 17 in January 2019, 70 in January 2020, 200 in July 2021.

**What one coin can take from a seller, as many times the share sold at 00:00 UTC**

| Places | A month held in units | Set again each day, summed over the month | Worst day, close to close | Worst moment inside a day, on Binance's mark price | Share that keeps that moment under 3 % of the account |
|---|---|---|---|---|---|
| 2 to 60 | 8.3 (1000SHIB, Oct 2021) | 4.8 (DOGE, Jan 2021) | 3.9 (DOGE) | 4.6 (SIREN, April 2026) | 0.65 % |
| 61 to 100 | 5.1 (MATIC, Feb 2021) | 3.2 (SIREN, March 2026) | 2.3 (JELLYJELLY) | 3.7 (SIREN) | 0.81 % |
| 101 to 160 | 12.4 (LAB, May 2026) | 5.8 (RAVE, April 2026) | 4.5 (UNFI, June 2022) | **11.3 (UNFI)**; HIFI 9.4 | **0.27 %** |

- **RAVE, April 2026:** place 113 that month. At one part in 60 set again each day it takes 9.6 % of the account, at one in 100 5.8 %; 3 % asks for a share of 0.52 % or less. Setting it again more often helps little: 3.3 times the share every hour, 4.1 every 8 hours, 5.8 every day. Its worst hour closed 58 % up.
- **A trade price is not the mark.** BABY traded at 100 times its price for a moment (5 June 2026); its mark rose 84 %. A stop order set on trades would have been filled up there; a margin account would not have been closed.
- **Funding in a squeeze is paid by the seller,** and comes every hour then: DEXE 88 % of what was sold in a month, SOON 77, H 71, LAB 58, RAVE 52 (17 % on 14 April alone).
- **On Kraken Futures at the time: 9 of the 65 worst coin-months** (XRP, ALGO, XLM, JASMY, MOODENG twice, ORDI, SOON, DEXE). RAVE, UNFI and HIFI have no contract there. Contracts Kraken has removed since cannot be seen: its list is of survivors.

**Ways it could pass falsely, and what I will ask of each**
1. **Daily closes only.** The worst fall and "no coin takes over 3 %" must be read inside the day, on the mark, by hours at least.
2. **The 3 % judged by the worst day instead of the sum of a squeeze.** RAVE took nine days. Both must be shown.
3. **A share chosen after seeing RAVE.** The number of coins or the share must come from a rule known then; my table above is hindsight, and so is any share read from it.
4. **2022-26 is not a test.** With version 1 beside it the bot already went from 1.59 to 1.94 there. The weight of a pass is on 2018-21 and on places 101 to 160.
5. **2018-19 cannot carry a book.** Too few coins, and no perpetual to sell before September 2019: those years are paper, and should be shown apart, with and without.
6. **"The coins Kraken lists" read from today's list.** Survivors only: that list can only flatter the seller less or more, not known which; it is not a third proof.
7. **Dead coins at their last price.** 67 coin-months stop inside a month. A seller gains when a coin dies: the last price must be one that traded, and the money must be shown with those months taken out.
8. **Funding left at zero before 2020, or at a mean in a squeeze.** It must be each day's own.
9. **The bot's size and "equal swing" fixed on all the years.** Both legs' sizes from their past only; the comparison at equal swing beside, said to be hindsight.
10. **The bot itself is flattered:** its replay chose knowing step 5's answers. A hedge that pays in its bad years may only be repairing that.
11. **0.2 of Sharpe is about one error** on eight years for two books that go together at 0.9 or so (a rough reckoning, to be made from their days). A pass by 0.2 on each list is one fact seen three times, not three.
12. **Costs of setting it again each day,** on small coins at the year's own spread, and the reset filled at the very close it is computed from: one hour later beside.

## 36. Finding 91: the bot's "being right" fell in 2022, 2025 and 2026
**The figures HOLD. The fall is much smaller than it looks, because the hard years were chosen for being bad.** (`right_again.py`; my drift and the conditions committed before any figure, 43edac5f044.) My own positions: v8 at its filed weights; the replay's equal the confirmed walk's days exactly.
**My drift, said first:** the average coin's mean daily move over ALL days since January 2016, up to the day before, the same for every coin.

| Being right, bps a dollar held a day (error by months) | Good years | 2022, 25, 26 | Fall, in errors | 2025-26 |
|---|---|---|---|---|
| v8, claimed | 55 (12) | 4 (7) | 4.0 | |
| v8, their drift, mine | 55 (11) | 4 (7) | 3.9 | -2 (8) |
| **v8, my drift** | **46 (10)** | **-5 (7)** | **4.0** | **-9 (7)** |
| Replay, claimed | 53 (14) | 23 (10) | 1.8 | 9 (10) |
| Replay, their drift, mine | 53 (13) | 24 (9) | 1.8 | 9 (10) |
| **Replay, my drift** | **45 (13)** | **13 (8)** | **2.1** | **2 (8)** |

**THE TRAP.** The book's own 104 months (v8's) drawn again into nine years: the skill is then constant by construction. The three years with the lowest gain are called hard, as was done.

| Gap of being right, six other years less the three | v8 | Replay |
|---|---|---|
| **By luck alone, middle (5 to 95 of 100)** | **32 (16 to 49)** | **33 (12 to 55)** |
| Real gap, 2022, 25, 26 against the six others | 49 | 35 |
| As large by luck, of 100 | **5.3** | **44** |

- **v8: not told, by a hair** (I had asked under 5). About two thirds of its fall is what the choice of years makes by itself. "4 errors" must not be quoted: that test takes the years as given.
- **Replay: mostly the choice of years.** Its own three lowest years are not even those: 2023, 2025, 2026.
- **What owes less to a choice: now.** The last 20 months against all before: with a constant skill a gap as large at that place comes 0.5 time in 100 for v8 and 1.6 for the replay. But a stretch as low SOMEWHERE in such a history comes 16 and 40 times in 100. Before and after 2022: 51 to 16 for v8 (2.2 errors), 57 to 23 for the replay (1.7).

**What fell: the timing of the market, not the choice of coins.** With each coin's link known at the date taken out:

| bps a dollar held a day | v8, good | v8, hard | Replay, good | Replay, hard |
|---|---|---|---|---|
| **Coin choice** (position x the coin's move beyond its link x the market) | 9 (4) | **9 (3)** | 5 (3) | **5 (3)** |
| **Market timing** | 36 (9) | **-13 (7)** | 39 (11) | **8 (9)** |

Coin choice is small and the same in both kinds of years, 2025-26 included (8 (3) for v8). Being long on the days the market rises was four fifths of the money, and that is what went.

**Who.** The longs, in 2022 as in 2025-26: v8's longs 46 (12) to -42 (22) in 2022 and -22 (10) in 2025-26. Its shorts did not fall: +117 (37) in 2022, 31 (17) since. All 15 strategies of v8 are lower a dollar held in the hard years; 3 make half of the fall (`cb9e472d5d4b` hourly, `0bc80c536cd5`, `9d13cf087af8`). In the replay 68 of 92 are lower, 6 make half.

**To say beside it:** "v8 has been right less often since 2025; how much less than chance would show cannot be told from nine years. What stopped paying is being in the market on the right days; choosing among coins paid as before, little." v8 was chosen knowing all these years, which raises its good ones.

# Part 37. Dig 19: the one rule, answered before any number (17:20 Paris, 25 December)
The rule: `opposites/RUN.md` part 4, first committed fab739cbb30 (opposite out, both sides, when the small coins' lead over 90 days is above 0). **No result of it computed by me; only the number of coins in list B was counted** (`opposites_b.py`, `.json`).

**The two choices: both right.** (1) The list held in each past month: today's list holds the coins that traded most in the last 90 days, often because they rose; it would push the lead up. Theirs is exactly minus what the seller earned, before funding and fees. (2) Both sides out: bitcoin kept alone would be another idea, a bet on the market, which the bot already makes.

**What list B really is (my lists)**

| | Coins in places 101 to 160 |
|---|---|
| Spot: first month with 15 | November 2020 (16), 52 in January 2021, 60 from February |
| Perpetuals: January 2022, June 2022, December 2022, from July 2023 | 23, 29, 33, 60 |
| UNFI, June 2022 | place 103, one of **29** |

- So B has nothing of 2018 to 2020, and with 90 days needed first it speaks from about February 2021, in the middle of the one season that matters. "Over all days" on B is nearly "2022-26" again.
- UNFI weighed 1/29 there. At 11.3 times its share on the mark that is 39 % of the sold side: over 3 % of the account as soon as the sold side is over 7.7 % of it (their range: 4 to 15 %).

**To settle before the run:** see the message's five points, kept in `RUN.md` of the dig if accepted: the first 90 days and the change from spot to perpetuals; the share of the day, not the average, in the 3 %; the plain pair as second yardstick; the calendar shifted at random; one day late on all years.

# Part 38. Dig 19: the one rule rebuilt (25 December, about 17:40 Paris). THE MISS HOLDS, on both lists
Author: `opposites/RUN.md` part 4, commit cf5b7f76a8a. Mine: `opposites_rule.py`, `.json`; own lists (made before the rule), prices, funding (8,479 coin-months) and marks (1,213). My conditions were committed first. (Part 37 was sent at 17:14, not 17:20.)

| Sharpe | A theirs | A mine | B theirs | B mine | B mine, on their days |
|---|---|---|---|---|---|
| Rule less bot, all (0.2 asked) | +0.08 | **+0.09** (0.08) | -0.07 | **-0.07** (0.08) | -0.04 |
| Rule less bot, 2022-26 (0.2 asked) | +0.14 | **+0.15** (0.12) | -0.05 | **-0.06** (0.12) | -0.02 |
| Plain less bot, all | +0.14 | +0.15 (0.11) | -0.02 | -0.05 (0.13) | -0.02 |
| Plain less bot, 2022-26 | +0.31 | +0.31 (0.13) | +0.11 | +0.07 (0.16) | +0.11 |
| Worst fall at equal swing, bot and rule | 17.9, 16.1 | 17.9, 16.1 | 18.1, 18.0 | 18.2, 18.1 | |
| Most one coin takes, % | 1.1 SIREN | 1.09 SIREN | 1.9 UNFI | 1.88 UNFI | |

- Day by day the plain pairs move together at 0.9999. In and out differ on 3 days of 2,832 on A.
- **One hole in theirs: March 2022 is missing from B** (31 days; I hold 26 coins). It also shifts the 90 days of April to June 2022: most of the 37 days that differ on B. No verdict moves.
- **Token exchanges:** my own search finds the same five among coins that could be held, no sixth. Left in, B's plain pair over all reads +0.05 in place of -0.05.
- **The miss is not made by something small.** Rule less bot, all then 2022-26: no costs at all +0.12, +0.18 on A and -0.02, 0.00 on B; engine's costs for the bot +0.09, +0.13 and -0.08, -0.06; one day late +0.09, +0.12 and -0.11, -0.10; half of the coins at random (60 draws) +0.07, +0.11 and -0.08, -0.06.
- **"Standing aside does harm since 2022, -0.17 (0.05)": the figure holds** (-0.17; 0.05 by 90-day blocks, 0.04 by halves of the coins), **the reason is simpler.** Calendars moved at random lose 0.15 too. The lead picks its days neither better nor worse than chance (as good at random: 65 of 100 on A, 79 on B); what costs is being out of a book that paid.
- Seasons on A: 645 points, 358 avoided, 345 missed on the 571 other days out. Theirs 644, 358, 342, 570.
- **"The ruin of one coin is solved" is too strong.** On the days the sold side was largest since 2022, a jump of 11.7 times (A) or 9.1 times (B) makes 3 %. UNFI did 11.3 on the mark: on B's largest day it would have taken 3.7 %. And UNFI's day was OUT in my calendar and IN in theirs, a matter of March 2022: standing aside protects from no single coin.

**To say beside it:** "The lead of the small coins does not say when to stand aside: any dates would have done as well. The plain pair's +0.31 since 2022 comes back, but on the years and the list where it was found; on places 101 to 160 it is +0.07 (0.16), below 0 in 2022, 2023 and 2026."

# Part 39. The ideas our loop grows, held together (25 December, evening, blind). NOTHING SHOWN beyond the bot
Asked: do the grown ideas bring anything the bot does not already hold? Mine: `grown_roots.csv`, `grown_own.py`, `.json`; definitions committed before any gain, figures (2c2c5a7b554) before opening the author's `held.py`. After: `grown_compare.py`, `.json`.

86 of the 180 drawn plans are grown (76 from an idea, 10 from a pattern), all in the first draw. Plans 1 and 91 have under 100 days of gain or loss before 2022: left out. Our cost, sizes from days to 2021 only. Errors: months and families drawn again together.

| 2022 to August 2026 | All grown: mine | Author's | Clean: mine | Author's |
|---|---|---|---|---|
| Plans, families | 84, 48 | 86, 64 | 33, 20 | 25, 20 |
| Sharpe | **0.03 (0.62)** | 0.20 (0.49) | **0.85 (0.45)** | 0.94 (0.38) |
| bps a day, at 10 % of swing to 2021 | 0.1 (1.6) | other size | 2.2 (1.5) | other size |
| Worst fall, same size, % | 17.6 | other size | 9.4 | other size |
| Link with the replay, days (weeks) | 0.76 (0.80) | 0.77 | 0.67 (0.70) | 0.50 |
| **Sharpe left without the replay** | **-1.72 (0.62)** | -1.20 (0.43) | **-0.21 (0.45)** | +0.27 (0.39) |
| Bot with a quarter of the risk in it, less the bot | -0.36 (0.14) | | -0.09 (0.14) | |

Clean = root born since 24 November, parent not confirmed. The replay alone: 1.50.

| Mine, bps a day (error by months) | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| All | -4.3 (1.5) | 2.5 (3.0) | 5.1 (4.3) | -1.9 (1.8) | -1.6 (1.6) |
| Clean | 0.3 (1.5) | 4.7 (2.9) | 4.9 (3.6) | 1.1 (2.4) | -0.8 (1.3) |

- **The author's figures come back** with their families, members and years of sizing: 0.19 and -1.21; 0.94 and +0.27. HOLDS.
- **Their +0.27 leans on missing dates.** 10 plans have a root whose day is "not known" in their table (24 November itself, or a run not in it). GitHub gives them: 24 November to 3 December. With them in, the left-over is -0.21. Neither differs from 0.
- **Their families are fewer:** an idea born from a pattern starts a new number there, though it grew from an older idea. By true roots 48 for 64, and among their 25 clean books 13 for 20: their errors by family are too small.
- **What sinks "all" is 11 hourly plans:** alone -1.93 after cost. The 68 daily ones alone 0.83, still the bot again: link 0.73, -0.38 (0.42) left.
- **Cost is not why nothing is left.** Before any cost on either side, the left-over is -0.96 (0.41) for all, -0.53 (0.39) for the clean.
- Looked at after, information: the split by bar, the before-cost lines, the reconciling.

**To say beside it:** "Held together, the ideas our loop grows are the bot again, less well." These are plans drawn at random, refused ones in, not the few the loop would keep; and with an error of 0.45 to 0.6 a small addition could not be seen. The ideas were written by readers of all years, so 2022 on is not unseen, which flatters them.

# Part 40. Dig 21 `breadth`: what could make the count wrong, sent before the author counts (25 December, about 23:00 Paris)
No figure of the author exists; I read no market data. `breadth_madeup.py`, `.json`: usual counts on made-up moves whose count is known (one market, 11 sectors; five draws each).

| Made-up, 252 days | True: held all long; mixed long and short | Counted: long | mixed as it comes | mixed, half of days x other half | directions for 90 % |
|---|---|---|---|---|---|
| 24 coins, whole | 1.5; 2.2 | 1.5 | 2.3 | 2.3 | 14 |
| 24 coins, average out | no meaning; 21.8 | 13,016 | 20.2 | 22.0 | 19 |
| 500 stocks, whole | 3.8; 13.6 | 3.8 | 13.4 | 14.0 | 141 |
| 500 stocks, average out | no meaning; 171 | 192,521 | **102** | **169** | 158 |

- "How many equal unlinked bets swing as this list does" is lost once the average is out: the equal list no longer swings, the count goes to infinity. The mixed count, N^2 / sum of squared links, keeps a meaning.
- Noise makes that one too LOW with many stocks and few days (102 for 171), not too high; the calmest mix is too high (1,484 for 3.8). Half of the days times the other half mends it.
- Two days of crisis in 252, whole: 14.1 falls to 1.9 (stocks), 2.3 to 1.3 (coins). One split left in, in one stock of ten: 14.1 to 16.7.

# Part 41. Dig 21: the count is read, the stop rule is NOT met; the coin side checked (25 December, about 23:50 Paris)
Author: `breadth/RUN.md`, count fb1844601ab. Asked of me only if it passed; I checked the figure the stop turns on, the coins. `breadth_coins.py`, `.json`: Binance perpetuals, my lists, halves of whole weeks.

| 100 most traded coins | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Common move out: theirs, mine | 72, 70 | 73, 79 | 58, 61 | 51, 49 | 60, 57 |
| Common move in: theirs, mine | 2.4, 2.2 | 4.0, 3.4 | 3.1, 3.0 | 2.1, 2.0 | 4.4, 4.7 |

- **The coin side HOLDS.** With places 1 to 200: 82, 104, 102, 95, 104. More coins give more, no market change needed.
- Five times 58 is 290 bets for stocks; theirs are 47, and 110 with sectors out as well. Survivors move it by a tenth. No fault I know of closes that gap.
- **The stock side is NOT rebuilt by me:** I have no stock prices here.
- To say beside it: 252 days a year against 365 makes stocks worse still, by 1.2 in Sharpe. What stocks have is a lower cost for large orders, not more separate bets.

# Part 42. Dig 22 `own_part`: my answer on the DESIGN, before anything is taught (26 December, just after midnight)
Design: `own_part/RUN.md`, commit dfdf7f359ea. No plain look-ahead found. `own_design.py`, `.json`: made-up moves, and 2021 prices only; no forecast made.

1. **The "money link" is not the money.** It averages each day's correlation; a day when a sold coin jumps is divided by its own large spread, so the loss is shrunk. Made-up, jumps on 10 of 100 days: average of days 0.022, all days taken together 0.007, rank link 0.025.
2. **Bitcoin as cover brings back Dig 19.** 2021, low b bought and high b sold, 1 each side: covered with BTC, 0.31 to 0.39 of (average coin less bitcoin) stays, sold. Covered with the average coin: -0.04 to 0.02.
3. Doubts that FALL: the share b takes the common move out well enough (left: 0.06 in the lowest fifth, -0.08 in the highest, at 1 and 5 days; 0.14 and -0.16 at 10); no coin of the list is nearly motionless (lowest usual own swing 0.94 % a day, ETH).
The other points are in the message sent.
