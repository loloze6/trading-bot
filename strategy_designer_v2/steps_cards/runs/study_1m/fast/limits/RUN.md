# Direction 5, `limits`: strategies made of limit orders

Question: does a strategy whose entry is an order waiting for the price pay, counted on the orders really filled? Rules and bar: `../BRIEFS.md`. Days to 2021-12-31 only; **nothing from 2022 read except fills** (no gain computed).

## State (2026-12-24, about 01:00 Paris)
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
| **Candidate: `C k4 half`** | **sent to the study session; 2022 on not read, not downloaded** |

**Variants counted: 40** (6 distances of the random entries, 6 of A, 12 of B, 8 of C, 4 of D, 4 of crossing 1; crossing 1 is judged on 63, crowd's 23 included). Bar: t 3.3 (2.9 when B was read, at 24).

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

## Corrections
- **Worst fall and largest use of money were too low** in my first messages (5 % and 45 %): midnight values hide what happens inside a day, and I had divided by the 20 coins of 2021 on days that had fewer. Valued by the minute: 11 to 13 %, and 67 %. The size for a 20 % fall was 3 to 4, it is 1.6 to 1.8. Sharpe and t (daily returns) do not move.
- `fills_check.py` had been broken by a change of mine and was not rerun; fixed. The 2022 figures move by 0.1 at most (a position still held when the candles end is now counted); with the old behaviour the file is identical.
- A short receives no funding where no rate is on file (as `fast.py` now). No change for the candidate, which never sells short. The way in and the way out were both charged from the start.

## Doubts
- **The years.** 2018 to 2021 only; 2021 is by far the best. A return measured on falls that came back in a market that recovered: one long fall that does not come back is not in the sample.
- "Purchases only" and `half` were chosen on the same days as they are judged on. The other coins confirm them, on the same market falls.
- 2018 and 2019 are weak on the 20 bps fill (1.2 and 0.3); on the coins of the time the last 4 months of 2018 lose (-2.3).
- In a fall every coin's order fills together: up to 67 % of the money at once, with no protection. The bot may be long at that moment too.
- Kraken's own spreads during a fall are not known here; 19 bps a market order was tried, not more.

## The last reading, ready and not run
`final.py`: the rule, the pass mark and the code are fixed; rehearsed on the days to 2021, it gives the published figures (6 of 6). Its pass mark, six conditions: on the 20 bps fill, Sharpe at least 0.5 and still earning one hour late, on Binance's minutes and on Kraken's mark price; and filled by Kraken's own trades only, above 0, on time and one hour late. **The fetch alone is allowed and running (it counts candles, shows no price); the reading is not: the study session said "not yet", a third checker rebuilds the rule first.** It refuses to run without the yes on file, and a second time.

## What the bot would need (words only, no build)
Every hour, for each flat coin, cancel the last waiting order and place one at the new level; learn at once when it fills; then place the exit at a limit, and a market order at the 4th hour; count the money these orders could need. The market version needs only a look at the prices every minute.

## Next
1. The third checker rebuilds the candidate from raw minutes (rules: `sim.py`'s header, `c_falls.py`; daily series: `daily/C k4 half.csv.gz`). 2. The study session's answer. 3. Crossing 3 (the 15-minute return), then direction 1's three hourly patterns, direction 4's engulfing candle, and direction 8's agitation as a condition: each a variant.

## Not looked at
Quoting both sides of thin coins; our own reversal strategies apart from the trend ones; forced closures (rule 6); a protection under the entry.

## Shared
`share/minutes.py`: the one-minute candles (Binance spot, to 2021) and the fill simulator, stop orders included. It refuses rows after 2021; it only walks forward from the decision.
