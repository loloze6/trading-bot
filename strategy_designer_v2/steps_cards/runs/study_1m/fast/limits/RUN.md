# Direction 5, `limits`: strategies made of limit orders

Question: does a strategy whose entry is an order waiting for the price pay, counted on the orders really filled? Rules and bar: `../BRIEFS.md`. Days to 2021-12-31 only; **nothing from 2022 read except fills** (no gain computed).

## State (2026-12-24, about 01:15 Paris)
| Step | Result |
|---|---|
| Fill simulator and its tests | done: 13 tests pass |
| Random entries | lose about the cost near the price; far from it they earn, because the price really comes back |
| Binance's minutes in place of Kraken's | **failed my own check**: a stricter fill is asked beside |
| A. Last hour's reversal at a limit | fails on the stricter fill |
| B. A fast fall bought, a fast rise sold, at a price set beforehand | 1 of 12 passes, by little |
| **C. Only the falls bought** | **6 of 8 pass** the bar of 3.3 |
| D. The same falls bought at market after the crossing | 3 of 4 pass (`k3 H4`: 2019 at 0.01) |
| The rules unchanged on 236 other coins, dead ones included | all pass the bar written for this test |
| Rule 17, the 25 coins most traded at the time | **the candidate stands** (Sharpe 3.19 / 2.05) |
| Rule 11, its 12 neighbours | all above 0.9 on the 20 bps fill |
| Crossing 1, panic x waiting orders | fails: t 3.14 / 2.94 for 3.3 |
| **The one reading of 2022-01-01 to 2026-08-31 of `C k4 half`** | **FAILS: 4 of its 6 conditions not met. The rule is closed** |
| E. Direction 2's trades by waiting orders | 0 of 4 pass |

**Variants counted: 44** (6 distances of the random entries, 6 of A, 12 of B, 8 of C, 4 of D, 4 of crossing 1, 4 of E; crossing 1 is judged on 63, crowd's 23 included). Bar: t 3.3 (2.9 when B was read, at 24).

## The final reading: it fails (2026-12-24 01:10 Paris, `final.py read`, once)
| # | Condition, after costs | Asked | Found | |
|---|---|---|---|---|
| 1 | Binance's minutes, 20 bps beyond: Sharpe | 0.5 | **-0.24** | fails |
| 2 | the same one hour late | above 0 | **-0.66** | fails |
| 3 | Kraken's mark price, 20 bps beyond: Sharpe | 0.5 | **-0.82** | fails |
| 4 | the same one hour late | above 0 | **-0.76** | fails |
| 5 | filled by Kraken's own trades, a tick beyond | above 0 | 0.83 | met |
| 6 | the same one hour late | above 0 | 0.44 | met |

| | To 2021, our coins, Binance | 2022 on, Binance | 2022 on, Kraken's trades |
|---|---|---|---|
| Sharpe, a tick / 20 bps | 3.29 / 2.28 | 0.95 / -0.24 | 0.83 / -0.25 |
| t, a tick | 6.69 | 2.06 | 1.68 |
| Right, of 100 | 76 | 69 | 69 |
| Gain a fill after costs, a tick | +92 bps | +19 | +21 |
| Fills a day | 2.6 | 4.6 | 4.2 |
| By year, a tick | 2.0, 2.2, 2.6, 5.1 | 1.4, 1.3, 1.3, -0.1, 1.9 | -0.9, 0.4, 1.3, 1.3, 2.9 |
| Worst hour / worst fall, size 1 | -11.5 / 11.3 % | -21.1 / 19.7 % (2025-10-10) | -7.6 / 8.7 % |
| With the bot, a quarter of the risk | 2.65 to 3.15 | 1.60 to 1.39 | 1.46 to 1.70 |

**What the years show.** Large hourly falls still come back more often than not, but by much less: a fill is right 69 times in 100 against 76, and earns about 20 bps against 92. That is no more than the doubt on the fill: ask that the market goes 20 bps beyond the order and nothing is left (0.3 in 2026, 0.0 or less in the four other years, on Binance). What is left on a tick is within the doubt: t 2.1 at best, 0.4 at Kraken's mark price. The falls are also more often everybody's at once: 59 fills in 100 come with 10 coins or more in the same hour, 33 before (the study session's count). No year from 2022 is like 2021, which carried the choice.
Not tried again, not adjusted, on these years. The figures on a tick are not a pass: the bar was the 20 bps fill, set before.
Said for the reader: on Kraken the rule starts 90 days after each coin's first candle, so 2022-07; Monero has no Binance candle after 2024-02-20; the last date printed, 2026-09-01, is an empty day of the account, no candle of it was loaded. More detail: `final_reads/limits_k4_half.json`, `final_figures.json` (its "a day" for 2026 divides by 365: it is 4.9, not 3.3).

## Findings
**1. The simulator** (`sim.py`, `test_sim.py`). Prices nobody can predict give 0 before costs at every distance (error 1 to 4 bps). On the real minutes with the hours in disorder, orders 2 and 3 usual moves away still earned 6 and 30 bps: my control was wrong, not the fills. A shuffled minute keeps its own fall and return; without them every distance loses 10 to 37 bps.

**2. Kraken fills fewer orders than Binance shows** (`fills_check.py`, 2022-03 to 2022-12, fills only). Asked before: Kraken fills 85 % of Binance's fills. Found: 59 to 70 % (BTC and ETH 90 %).
| Binance went beyond the limit by | 0 to 2 bps | 2 to 5 | 5 to 10 | 10 to 20 | 20 to 30 | more |
|---|---|---|---|---|---|---|
| Kraken fills | 29 % | 41 % | 64 % | 87 % | 96 % | 99 % |

(Counting a fill when Kraken's quotes, not only its trades, go beyond our price.) In 2022 nobody traded in 48 % (BTC) to 99 % (ZEC) of Kraken's minutes. **So every strategy must pass on two fills: a tick beyond, and 20 bps beyond**, where the share filled equals the one by Kraken's own trades (14.1 against 14.4 % at 1 usual move).

**3. A, the last hour's reversal: the ceiling of 2.9 is not reachable** (`a_reversal.py`).
| Waiting at | Filled | t, a tick beyond | t, 20 bps beyond |
|---|---|---|---|
| the best price, out at market / limit | 90 % | -2.9 / -1.0 | -11.0 / -15.6 |
| 0.5 usual move | 47 % | 2.1 / 2.9 | -3.4 / -6.8 |
| 1 usual move | 22 % | 4.0 / 4.3 | 0.0 / -2.6 |

The orders missed would have made 54 to 135 bps, the filled ones 4 to 26. What is left is in the orders barely crossed: those Kraken often did not fill.

**4. B, levels set beforehand** (`b_levels.py`): every hour a purchase waits k usual hourly moves under the price and a sale above, 60 minutes; out at market 4 hours after the decision.
| k | Filled | Fills a day | Gain a fill, after costs: purchases / sales | t, a tick | t, 20 bps |
|---|---|---|---|---|---|
| 2 | 5.8 % | 30 | +50 / -26 bps | 3.85 | -0.03 |
| 3 | 2.1 % | 11 | +87 / -31 | 3.85 | 2.03 |
| **4** | 1.0 % | 5 | +127 / -21 | **3.96** | **2.97** |

Held 24 hours, past lows and highs of 1 and 7 days, and the usual move of the last day only: all fail.

**5. Trying to break k = 4** (`b_check.py`; a tick / 20 bps beyond):
| | t |
|---|---|
| as it is | 3.96 / 2.97 |
| without its 10 best days (they hold 53 / 70 % of the gain) | 2.77 / 1.34 |
| BTC and ETH alone | 2.33 / 1.42 |
| orders live a minute later | 3.97 / 3.00 |
| market orders at 19 bps | 3.26 / 2.34 |
| one hour late | 3.46 / 1.78 |
| Binance's perpetuals, 2020 and 2021 | 4.54 / 3.46 |

19 coins of 20 earn. **Falls come back, rises do not:** the sales lose everywhere.

**6. C, only the falls** (`c_falls.py`; each hour a purchase waits k usual moves under the close; `half`: out at a limit once half the way back is won, else at market after 4 hours). "Purchases only" was thought of after seeing that sales lose.
| | Right, of 100 | After costs, bps a fill | t, a tick | t, 20 bps | the same, one hour late | the same, without the 10 best days | A year, a tick / 20 bps |
|---|---|---|---|---|---|---|---|
| k 3, 4 hours | 61 | +87 | 5.28 | 4.36 | 3.46 | 3.29 | +40 / +31 % |
| k 4, 4 hours | 64 | +127 | 4.51 | 3.95 | 3.50 | 2.88 | +28 / +24 |
| k 5, 4 hours | 65 | +182 | 4.37 | 3.88 | 3.49 | 3.07 | +21 / +18 |
| k 4, 1 hour | 67 | +66 | 4.28 | 3.02 (fails) | 1.47 | 1.40 | +51 / +35 |
| k 4, 8 hours | 62 | +169 | 3.86 | 3.52 | 3.17 | 2.84 | +17 / +15 |
| ladder 3, 4, 5, 6 | 63 | +122 | 4.98 | 4.29 | 3.77 | 3.45 | +26 / +21 |
| k 3, half | 75 | +48 | 5.61 | 2.37 (fails) | 2.67 | 0.91 | +24 / +10 |
| **k 4, half** | **76** | **+92** | **6.69** | **4.63** | **4.00** | **3.57** | +21 / +14 |

**7. The candidate, `k4 half`** (`b_check.py C`; a tick / 20 bps beyond): Sharpe 3.29 / 2.28; years 2018 to 2021: 2.0, 2.2, 2.6, 5.1 / 1.2, 0.3, 1.6, 4.1; 20 coins of 20 earn; BTC and ETH alone t 4.7 / 2.7; market orders at 19 bps t 6.4 / 4.4; without the market's own move 6.5 / 4.4; Binance's perpetuals 2020 and 2021 t 6.7 / 4.9; worst day -5.1 / -5.4 % on midnight values (2020-03-12), but -11.6 / -12.4 % valued by the minute (finding 11). 2.6 fills a day over 20 coins, on 597 separate days. The money at work is 0.4 % on average, 67 % at most. A quarter of the risk in it takes the bot from 2.65 to 3.15 (a tick).

**8. No order needs to wait** (`d_market.py`): a market purchase in the minute after the crossing, 9.5 bps paid: `k 4` t 4.01, `k4 half` t 5.75 / 4.75; five minutes after the crossing `k 4` still 3.76. So the gain does not hang on doubtful fills; the waiting order saves the fee.

**9. Not the survivors' luck** (`others.py`; 236 other coins Binance listed to 2021, dead ones included, only when 1 million USD a day was traded; the 4 final coins not downloaded). Same years, so the same market falls: it tests the coins, not the years.
| Unchanged | Coins that earn | t, a tick | t, 20 bps | without the 10 best days |
|---|---|---|---|---|
| B, purchases and sales | 201 of 232 | 5.42 | 3.83 | 2.80 |
| purchases only, k 4 | 202 of 231 | 4.03 | 3.24 | 2.35 |
| **k 4, half** | 215 of 231 | 6.40 | 4.36 | 3.18 |
| at market, k 4 | 194 of 231 | 3.33 | 3.33 | 2.48 |

**10. The coins most traded at the time** (`at_the_time.py`, rule 17; the 25 most traded of each day, dead ones in; 2018-08-26 to 2021; 42 % ours at most):
| | Sharpe, a tick / 20 bps | one hour late, 20 bps | 2018 (4 months), 19, 20, 21 on 20 bps | double cost, t on 20 bps |
|---|---|---|---|---|
| **`k4 half`** | 3.19 / 2.05 (t 5.83 / 3.75) | 1.84 | -2.3, 0.7, 1.9, 4.9 | 3.30 |
| the same bought at market | 2.99 / 2.53 (t 5.46 / 4.63) | 1.15 | -2.1, 0.9, 2.3, 5.4 | 3.62 |

A fill gains 79 bps on our coins, 99 on the others: our list did not flatter it. 80 coins of 89 earn. By separate fall (fills less than 24 hours apart are one): 356 falls, 83 of 100 gain, t 6.7 (a tick). Longest time without a new high: 202 days. **Its 12 neighbours** all earn: t on 20 bps 1.75 (k 2.67), 3.02 (3.3), 3.90 (4.7), 3.93 (5.33), and 2.73 to 4.34 for the other settings.

**11. It has no protection: the size it can bear** (`size.py`; the account valued every minute; a tick / 20 bps beyond):
| | Our coins | The most traded at the time |
|---|---|---|
| Size 1: worst hour | -11.5 / -11.8 % | -12.7 / -13.0 % |
| Size 1: worst day | -11.6 / -12.4 % | -12.8 / -13.2 % |
| **Size 10: worst hour** | **-115 / -118 %: the account is gone** | **-127 / -130 %** |
| Size with a 20 % worst fall | 1.8 / 1.6 | 1.7 / 1.6 |
| A year at that size | +45 / +24 % | +34 / +19 % |
| Most money at work at size 1, times the account | 0.67 | 0.57 |

The worst hour is 2021-05-19 at 12:54 UTC, the worst day ends on 2020-03-13. The money at work is 0.4 % on average, but it is all needed in the same hour: the average does not invite a larger size.
**The distance to 2 % a day** at that size: about 0.08 % a day (a tick) or 0.05 % (20 bps) on the most traded coins: 4 or 2 % of the way. Closer would take more separate falls (more coins), not a larger size.

**12. Kraken today** (`fills_check.py fills26`, 2026-06 to 08, fills only): Kraken's own trades fill 89 to 93 % of Binance's fills at every distance (59 to 70 in 2022): **my first check, 85 %, passes on today's market**. Under 2 bps beyond 46 %, 5 to 10 bps 81 %, over 10 bps 94 % or more. The 20 bps fill is now a harsh one.

**13. Not the panic seen twice** (`panic_days.py`): panics hold 45 % of the fills and 33 % of the gain; +65 bps a fill there (t by day 2.3), +111 outside (t 8.8). How far the price runs beyond a waiting order:
| | in the same minute: middle, 1 in 10 | in 15 minutes | in the hour | 
|---|---|---|---|
| in a panic | 45, 178 bps | 203, 965 | 305, 1,331 |
| outside | 35, 153 | 95, 372 | 137, 533 |

**14. Crossing 1** (`x1_panic.py`): in a panic, purchases 1 or 2 usual moves under the half of the coins that fell most. All four earn on a tick; the best, k 2 held 4 hours: +227 bps a fill, t 3.14 / 2.94, for 3.3 asked. Fails: 406 hours of panic in 40 months are too few.

**15. E, direction 2's trades by waiting orders** (`e_learning.py`; its wish untouched, to 2021; Sharpe after costs; asked: 0.2 above `market` on both fills):
| | a tick | 20 bps | a tick, one hour late | at a limit, of 100 dollars (a tick) |
|---|---|---|---|---|
| all at market (direction 2 has 3.68) | 3.79 | 3.79 | 2.87 | 0 |
| best price 15 minutes, then market | 4.18 | 1.39 | 3.35 | 75 |
| best price 60 minutes, then market | **4.33** | **0.65** | 3.43 | 84 |
| half a usual move away, 60 minutes, then market | 3.87 | 1.87 | 2.58 | 47 |
| entries never at market | 4.26 | 2.13 | 3.18 | 47 |

Fails. Not for the reason written before (the price leaving): on a tick, 4.4 bps a dollar are lost by waiting and 5.6 to 6.3 of cost saved. The whole answer hangs on whether an order barely crossed is filled, which candles cannot say: at the best price that is most of the orders. Only orders really placed could tell.

**16. Recorded from 2026-12-24 01:22 to 2026-12-25 03:01 Paris, closed: how often is an order at the best price really filled on Kraken?** (`live/`; asked by the study session). `record.py` writes Kraken Futures' public stream for the 25 coins, `paper.py` follows a paper order of 25 USD on each coin at each full hour, behind the size shown. No order is sent, no key is used. Rules in `paper.py`'s header, written before any figure; result in `live/table.json`. `patient.py` (the study session, 02:40: "what does an order that must be done really cost when it is patient?") sends paper orders every 5 minutes, not moved or following the price, 5 to 60 minutes, then at market, unfilled ones included; two recorders run since 02:45 because the connections are cut about once an hour. First table due 08:00 Paris, a fuller one 16:00. After a container restart: `export STUDY_CACHE=/root/study_cache; for s in stream stream2; do setsid nohup limits/live/keep.sh $s & done`; the hours missed stay missing, the orders already counted are in `live/orders.csv.gz`.
   *First look, 05:10 Paris (3 clock hours, 1,084 orders, a quiet night: no conclusion).* The rule written beforehand fills an order when the other side's best price merely reaches ours: that made 825 of 980 fills. A second reading, `proven` (trades only), was added after seeing the figures; the first is kept unchanged. At market at once 8.4 bps; waiting 60 minutes, not moved, unfilled included: 4.2 bps by the first reading, 7.5 by the second (gain 0.9, error 1.3). The answer lies between the two and this record cannot say where; a conclusion must hold in both.
   *First table, 08:05 Paris (2,284 orders decided 02:15 to 06:00 Paris: 4 clock hours and one decision of a fifth; quiet night: no conclusion).* At market at once 8.4 bps. Not moved, unfilled included, rule as written / proven by trades only: 5 min 5.6 / 7.6; 15 min 4.6 / 7.4; 30 min 3.6 / 6.6; 60 min 3.2 / 6.5 (92 / 84 of 100 filled; the unfilled ones cost 52 / 45). Following the price: 4.8 to 5.6 / 7.9 to 8.7, so nothing gained once fills are proven. `with` the last hour's move is not worse than `against` in this night, against what was expected. Coins with a half spread above 5 bps: 60 minutes gain 6.8 / 0.0: there the answer is all in the reading.
   *Busy coins, 16:00 Paris table (decided 02:15 to 13:55 Paris: 3,436 orders on 14 busy coins, 12 clock hours of which one nearly empty; under 24 hours and a holiday eve: no conclusion).* It replaces the two tables above. Gain over going to market at once (6.8 bps), order not moved, unfilled ones included, error between hours in brackets:
   | | 5 min | 15 min | 30 min | 60 min |
   |---|---|---|---|---|
   | proven by trades | 0.6 (0.4) | 0.5 (0.5) | 0.5 (0.8) | 0.3 (1.4) |
   | rule as written | 2.3 (0.4) | 2.6 (0.5) | 2.6 (0.7) | 2.5 (1.1) |

   Following the price, proven: 0.5 (0.3) at 5 min, 0.0 from 30 min. With / against the last hour's move, 15 min, proven: 0.8 (0.7) / 0.2 (0.7). By half spread, 15 min, proven: under 1 bp (BTC, ETH, XRP) 1.45 (0.58); 1 to 2 (DOGE, SOL, SUI, TAO) 0.5 (0.6); 2 and more 0.15 (0.6). Quiet coins: -0.3 (0.8).
   Holes: 1,140 orders thrown away, 516 from 01:46 to 02:16 Paris, 624 from ONE break of a few seconds at 12:46 Paris that cut all four recorders (every order of the hour before it is lost).
   *Left open:* BTC, ETH and XRP are 2.5 errors from 0, but picked out after seeing three groups. One reading on the next 12 hours, frozen in `patient.py`'s header, then the recorders stop.
   *Last reading, 25 December 03:00 Paris: DOES NOT HOLD; the subject is closed and the recorders are stopped* (`live/last.py`, `last.json`). BTC, ETH, XRP together, proven, 15 minutes, the 12 new clock hours only: gain 1.05 bps, error 0.73 = 1.4 errors, under the 2 asked; 792 orders of 864, 72 lost to holes. BTC 1.2 (0.7), ETH 1.3 (0.7), XRP 0.7 (1.2). As written: 2.3 (0.4).
   Beside, not judged: the 24 hours together give 1.25 (0.46), 2.7 errors, but half of them are the hours that made me pick these coins. So: not shown, not excluded either; a saving of about 1 bp may be there.
   Worth to the bot if true (`live/worth.py`): these coins are 17 of 100 dollars it traded since 2022 (15 in 2026), so 1.05 bps there = 0.18 bps on its average dollar.
   All 14 busy coins, 24 clock hours, 7,156 orders, proven, not moved: 5 min 0.05 (0.45), 15 min -0.03 (0.63), 30 min -0.4 (0.9), 60 min -1.1 (1.2): nothing. As written 1.9 to 2.3. Orders thrown away in all: 1,766. Christmas Eve and night only: not a normal market.

## Corrections
- **Fills made by trades older than the order** (2026-12-24; fault found by direction 11, count asked by the study session; `first_minute.py`). Kraken Futures' trade candles open at the close of the candle before. So the first candle with a trade after an order can show as its low a trade made before it; on a thin coin that candle may come minutes later, not only in the first minute. The right rule: a low counts only if it is under its candle's open, in every minute. The final reading's `Kraken trades`, same orders:
  | | Fills | After costs, bps a fill | Sharpe | One hour late | 20 bps beyond |
  |---|---|---|---|---|---|
  | as read | 6,882 | 20.7 | 0.83 | 0.44 | -0.25 |
  | first minute only | 6,880 | 20.6 | 0.82 | 0.42 | -0.25 |
  | **every minute (the right one)** | **6,808** | **17.5** | **0.65** | **0.36** | **-0.37** |
  | no fill at all in the first minute | 6,861 | 19.7 | 0.78 | 0.39 | -0.29 |

  Conditions 5 and 6 are still met, 1 to 4 do not use these candles: **the verdict, FAILS, does not move.** The reading's own file is left as it came out.
  My fills checks used the same candles (`fills_check.py ... fresh`). How often Kraken filled, by how far Binance went beyond (2022): under 2 bps 21 % (I had said 29), 2 to 5: 34 (41), 5 to 10: 59 (64), 10 to 20: 85 (87), 20 to 30: 96 (96). In 2026: 45 (46), 64 (65), 81 (81), 94, 96. **The 20 bps bar stands.** The column "as Kraken filled", drawn from the first figures, is a little too kind; it passed nothing and is not run again.
- **Worst fall and largest use of money were too low** in my first messages (5 % and 45 %): midnight values hide what happens inside a day, and I had divided by the 20 coins of 2021 on days that had fewer. Valued by the minute: 11 to 13 %, and 67 %. The size for a 20 % fall was 3 to 4, it is 1.6 to 1.8. Sharpe and t (daily returns) do not move.
- `fills_check.py` had been broken by a change of mine and was not rerun; fixed. The 2022 figures move by 0.1 at most (a position still held when the candles end is now counted); with the old behaviour the file is identical.
- A short receives no funding where no rate is on file (as `fast.py` now). No change for the candidate, which never sells short. The way in and the way out were both charged from the start.

## Doubts
- **The years.** 2018 to 2021 only; 2021 is by far the best. A return measured on falls that came back in a market that recovered: one long fall that does not come back is not in the sample.
- "Purchases only" and `half` were chosen on the same days as they are judged on. The other coins confirm them, on the same market falls.
- 2018 and 2019 are weak on the 20 bps fill (1.2 and 0.3); on the coins of the time the last 4 months of 2018 lose (-2.3).
- In a fall every coin's order fills together: up to 67 % of the money at once, with no protection. The bot may be long at that moment too.
- Kraken's own spreads during a fall are not known here; 19 bps a market order was tried, not more.

## What the bot would need (words only, no build; the rule failed, so nothing to build)
Every hour, for each flat coin, cancel the last waiting order and place one at the new level; learn at once when it fills; then place the exit at a limit, and a market order at the 4th hour; count the money these orders could need. The market version needs only a look at the prices every minute.

## Next
Nothing: finding 16 is closed (no saving shown by waiting at the best price). Crossing 3 and direction 1's hourly patterns were dropped with the study session (the strict fill would say no to both for the same reason).

## Not looked at
Quoting both sides of thin coins; our own reversal strategies apart from the trend ones; forced closures (rule 6); a protection under the entry.

## Shared
`share/minutes.py`: the one-minute candles (Binance spot, to 2021) and the fill simulator, stop orders included. It refuses rows after 2021; it only walks forward from the decision.
