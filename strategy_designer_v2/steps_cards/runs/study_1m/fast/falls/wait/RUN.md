# Dig 7, part 3: the wait after a fall shared by nearly all coins
**2026-12-24, 12:15 Paris. Since 2022 the price does not go down in the hours after the sign: it goes nowhere, widely. So orders waiting under it get nothing better than a purchase at market at once: 0 of 36 lines pass. The shared moment does not save my closed rule either.**
Rules and expectations: `wait.py`'s header (committed before any figure). 109 moments 2022-01 to 2026-08, 86 in 2018-21, the design session's own list; my 25 coins (19 of its 24); Binance's minutes; each moment one vote. These years prove nothing alone.

## 1. Inside the hours (average coin, % from T, the sign's hour; error)
| | 1 h | 4 h | 8 h | 12 h | 16 h | 24 h | 48 h |
|---|---|---|---|---|---|---|---|
| 2022-26 | -0.11 (0.18) | +0.15 (0.23) | +0.12 (0.35) | +0.31 (0.39) | +0.92 (0.39) | +1.30 (0.44) | +1.11 (0.62) |
| 2018-21 | -0.29 (0.34) | -0.18 (0.36) | -0.93 (0.48) | -0.55 (0.57) | -0.80 (0.61) | +0.75 (0.70) | +1.42 (0.74) |

- It goes both ways a lot: in the 12 h after D (T + 1 h) a coin's lowest point is 3.5 % under and its highest 3.7 % over (ordinary hours: 2.8 and 2.3). The low has no hour of its own: 24 of 100 in the first hour, 36 of 100 after the sixth.
- By year at 12 h: +0.45, +0.62, +1.24, **-0.59**, +0.21. Only 2025 fell inside the wait (-1.15 % at 8 h, error 0.85); 2018-21 did (-0.93 % at 8 h).

## 2. Buying orders placed at D, sold at D + 24 h, net bps a dollar planned (filled 20 bps beyond)
At market at once: **+103 (48)** since 2022, +129 (69) in 2018-21. Minus that:
| Depth, usual hourly moves | Wait | Filled of 100 | Unfilled bought at the end, 2022-26 | 2018-21 | Unfilled left, 2022-26 | 2018-21 |
|---|---|---|---|---|---|---|
| best price | 1 h | 75 | -12 (7) | -17 (14) | -8 (20) | -38 (25) |
| best price | 12 h | 91 | -20 (13) | -10 (13) | -18 (15) | -29 (20) |
| 1 | 4 h | 59 | -8 (14) | +8 (21) | -3 (30) | -31 (35) |
| 1 | 12 h | 74 | -17 (21) | +29 (19) | -19 (23) | -3 (28) |
| 2 | 4 h | 36 | -4 (17) | +25 (27) | -22 (39) | -31 (42) |
| 2 | 12 h | 56 | -18 (25) | **+60 (28)** | -19 (30) | +21 (37) |
| 4 | 12 h | 27 | -36 (33) | +65 (45) | -28 (46) | +8 (58) |

All 36 lines, by year: `orders.csv`. Best since 2022: +1 (13). 0 pass the bar; on as many ordinary hours the best of 36 reaches 2.1 errors by luck. Kraken's mark price (from 2022-04) and one minute later say the same (at most 11 bps away).
- Why: an order under the price is filled where the fall goes on, and missed where it comes back at once. The better price and the smaller fee (about 7 bps) only pay for that.
- To 2021 the price did go lower inside the wait, and waiting 12 h then buying (1 or 2 moves deep) paid in 3 and 4 years of 4. Since 2022 only in 2025, the one year that fell inside the wait. Perhaps the same change as fact B16, bought back sooner (guess).

## 3. My closed rule (4 hourly moves under, every hour) inside the 24 h after the sign
Net bps a fill, 20 bps beyond: 2022-26 **-10 (12)** inside against -6 (4) outside; 2018-21 +124 (13) against +49 (7). A tick beyond: +18 against +19 since 2022.
By moment, one vote each: +54 (18), above 0 in 5 years of 5. **Not a gain an account can have:** it bets the same on a moment with 2 fills as on one with 60, and the number of fills is known only afterwards; the moments with most fills are those that go on falling. Per dollar the shared moment changes nothing since 2022. (Errors by fill are too small: coins fall together.)

## 4. Seen after the figures, not a find: the return comes in the second 12 hours (`when.py`)
| % | 0-12 h | 12-24 h | 24-36 h | 36-48 h |
|---|---|---|---|---|
| 2022-26 | +0.31 (0.39) | **+1.05 (0.38)** | -0.35 (0.30) | +0.14 (0.26) |
| 2018-21 | -0.55 (0.57) | **+1.35 (0.56)** | +0.44 (0.46) | +0.39 (0.42) |

12 to 24 h is above 0 in nine years of nine. It is not the clock: the same moments moved by whole days never give as much (2,000 times; those days are calmer, so this flatters; by its own error it is 2.8 and 2.4 errors).
But no rule follows since 2022: the second half beats the first by 0.74 (0.63), not told apart; bought at T + 12 h and sold at the same hour it nets +65 (43) bps against +103 (48) at D, the worst moment the same (-19 %). To 2021 it was the better one: +156 (59) against +128 (68).

## Against what I expected
Right: shallow orders about equal to market. Wrong: deep orders have no high gain left since 2022, and my rule is not better inside.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| After a shared fall the price goes nowhere for 12 h, then rises | 0-12 h +0.31 % (0.39), 12-24 h +1.05 (0.38); 2018-21 -0.55 (0.57), +1.35 (0.56); 12-24 h above 0 nine years of nine | 2018-26, 25 coins, 195 moments | unknown | windows seen after the figures; the two halves are not told apart since 2022 | no hurry after the sign: an hour late costs nothing | `falls/wait/when.py` |
| Waiting orders do not improve that purchase | best of 36 lines +1 bp (13) since 2022; 12 h at 2 moves +60 (28) in 2018-21, -18 (25) since | same | measured: filled where the fall goes on, missed where it comes back | 25 USD orders; candles, not queues | buy at market | `falls/wait/wait.py` |
| Falls 4 hourly moves deep pay no more inside a shared moment | -10 bps a fill (12) against -6 (4) since 2022; +124 against +49 to 2021 | same | unknown | per moment +54 (18), which no account can have | none | `falls/wait/wait.py` |

**Next question it opens:** what happens around the 12th hour (who buys then: open contracts, spot against perpetual, the US hours)? For part 1, which has those data.

**Limits:** SOL, XLM, UNI, LINK, SHIB missing; market orders charged an ordinary spread, though it is wider in a fall (that flatters the purchase at market at once); 36 lines, 4 windows and one closed rule read.
To rerun: `STUDY_CACHE=DIR VENV_PYTHON falls/wait/wait.py`, then `when.py` (under a minute; the minutes come from `limits/fetch_minutes.py` and `limits/final.py fetch`).

# Who starts buying around the 12th hour? (`who.py`, 28 cells written before; `who_after.py`, read after)
**2026-12-24, 12:35 Paris. Nobody in particular that these data show: neither spot nor perpetual buyers step forward, no clock hour, no midnight. One thing is told from luck and new: the return comes after the falls where many dollars KEEP being traded during the first 12 hours.**
Hourly public files of Binance (spot; perpetual from 2020; open contracts from 2021-12 for most coins, so nothing before 2022). Each measure against the coin's own 30 days before. Luck bar: 3.2 errors (the largest of the cells on the moments moved by whole days, 95 of 100 under).

| Question | 2022-26 (errors) | 2018-21 (errors) | Told? |
|---|---|---|---|
| Dollars traded, second half against first: spot | -12 % (-3.6) | -12 % (-3.3) | yes, expected: the noise dies out |
| the same, perpetual | -9 % (-2.8) | -11 % (-2.2) | no |
| Buyers' share beyond what the price brings, second half against first: spot, perpetual | -0.1 point (-0.9), 0.0 (-0.3) | +0.3 (1.9), -0.4 (-3.6) | no |
| Buyers come before the price, hour by hour: spot, perpetual | 1.8, 2.2 errors | 0.3, 0.7 | no |
| Spot's share of all dollars | -0.4 point (-4.4) | -0.2 (-0.9) | no: spot does not come first, if anything it withdraws |
| Open contracts | -0.8 % in the first half, -0.3 % in the second (1.6) | none | no |
| Funding, perpetual over spot: back up a little in the second half | 2.8, 2.6 | 1.1, 1.1 | no |
| UTC 12 to 17, an hour | +14 bps (3.0) | -3 (-0.3) | no |
| Before, after the first midnight; weekend; bitcoin ahead | 0.5, 1.2; 0.4; -2.0 | -0.7, 1.5; -1.2; -2.0 | no |
| **Perpetual dollars in hours 1-12, link with the return of hours 13-24** | **+0.34 (3.7)** | **+0.27 (1.7; 40 moments, from 2020)** | **yes** |
| the same, spot dollars | +0.31 (3.4) | -0.03 (-0.2; 85 moments) | no: absent to 2019 |
| Return of hours 1-12, link with 13-24 | -0.28 (-3.1) | -0.06 (-0.5) | no, just under the bar |

**The one new cell, looked at again afterwards** (return of hours 13-24, bps, by third of perpetual dollars in hours 1-12):
| | Few dollars | Middle | Many |
|---|---|---|---|
| 2022-26 | -48 (63) | +76 (39) | **+252 (79)** |
| 2020-21, 40 moments | +22 (203) | +168 (85) | +343 (118) |

Above 0 each year: 2022 to 2026 +0.31, 0.46, 0.10, 0.37, 0.58; 2020 0.00, 2021 +0.51. The same once the price's move in the first half, or the dollars already traded at the sign, are taken out. Over the whole 24 h it is weaker: +161 (70) against +61 (51) in the upper and lower half, not told apart.
Why: unknown. Two guesses: the sellers who must sell are still being served, and the price jumps when they are done; or simply that hot moments move more, and up is the usual way. The first would show in open contracts: moments that came back most lost 1.0 % more of them in the second half, the others none; read afterwards, and hour by hour the link is not told (-0.13, error 0.10).

**The "12th hour" itself is less sharp than it looked:** hour 13 gives +29 bps (11) since 2022, but its middle moment 9, and 3 moments of 109 (2024-08-05 the largest, +5.8 %) make over a third of it; in 2018-21 it is -17 (27). The return is spread over hours 13 to 20. The second half as a whole is broad: middle moment +113, 67 of 100 up; +98 (25) without its 5 best and 5 worst.

Against what I expected: right on the dollars dying out and on the clock; wrong on spot (it does not buy first) and on nothing being in B.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| After a shared fall, the falls still heavily traded 12 hours later come back more | hours 13-24 by third of dollars traded in hours 1-12: -48 (63), +76 (39), +252 bps (79); link 0.34 (3.7 errors), five years of five | 2022-26, 109 moments; 0.27 (1.7) in 2020-21; nothing on spot dollars in 2018-19 | unknown | one cell of 28; half of it may be that hot moments move more | keep, add or leave at the 12th hour | `falls/wait/who_after.py` |
| Nobody visible starts the return | buyers' share, spot first, funding, clock, midnight, bitcoin: none told in both periods | 2018-26 | - | hourly data; who trades is not in it | stop looking for a buyer there | `falls/wait/who.py` |

**Next question it opens:** decided at the 12th hour only on what is known then (dollars above the middle of the PAST moments): keep the position, or leave? One rule, to be written and frozen before it is looked at, on coins not used here (SOL, XLM, UNI, LINK, SHIB and the coins of the time). Not started: it is the study session's to say.

# Stay or leave at the 12th hour? (`stay.py`, one rule frozen before any figure; `stay_after.py`, read after)
**2026-12-24, 12:30 Paris. The rule does NOT hold: it gains +23 bps a moment over always staying, error 36, above 0 in 2 years of 5. The sign under it is there on coins not used to find it: when many dollars are still traded, the next 13 hours bring +253 bps, else -35: difference 288 (110), reached by 0.2 of 100 shuffles.**
It judges the coins, not the moments: the same weeks as the find, and coins move together. Only moments to come can prove it.
**Mended 2026-12-25, 18:20 Paris; the verdict does not move.** Binance's monthly files miss five days of 2022 (26 to 28 February, 1 and 2 April) for some 40 coins; the events session told me. A coin with a missing day was off the list of the 30 for a month. The days now come from the daily files (`stay.py fetch`): 4 moments of 2022 change, no figure moves by more than 7 bps, the figure judged goes from +22.4 to +22.8 (36). No price held before was changed. The figures below are the mended ones; the first are in git (ede45d2dcef).

The rule: bought an hour after the sign; at the 12th hour, stay to the 25th if the perpetual dollars traded in hours 1 to 12 (each coin against its own 30 days before) are at least the middle of the EARLIER moments; else sell. 9.5 bps a side in both branches.

| 2022-26, 109 moments, net bps a moment | TIME: 30 most traded of the time, dead ones in, 377 names | FIVE: SOL, XLM, UNI, LINK, SHIB |
|---|---|---|
| Always stay | +85 (57) | +116 (50) |
| The rule | +108 (45) | +139 (44) |
| **The rule minus always stay** | **+23 (36)** | **+23 (25)** |
| by year 2022 to 2026 | +66, -5, +164, -16, -108 | +4, -21, +113, +14, +10 |
| shuffles as good, of 100 | 1.5 | 0.2 |
| Moments kept / left | 40 / 69 | 55 / 54 |
| Hours 13-25: kept / left | +253 (94) / -35 (57) | +214 (70) / -46 (50) |
| **Difference** | **288 (110)** | **261 (86)** |
| by year | 511, 245, 603, 159, 18 | 152, 38, 611, 295, 258 |
| Decided one hour later: the rule minus stay; difference | +26 (34); 232 (98) | +20 (24); 177 (79) |
| 2020-21 (27 and 14 moments): the rule minus stay | **-100 (116)** | +56 (187) |

- The conditions written: above 2 errors (no: 0.6), 4 years of 5 (no: 2), 5 shuffles of 100 (yes), above 0 on the five (yes). So: "the sign is there, the rule is not worth it", as written beforehand.
- Why the rule gains little though the sign is true: the moments it leaves do not lose enough (-35 bps). It saves time in the market (out of 63 moments of 100 after 12 hours, a spread of 4.7 % instead of 5.9 between moments), not money. The few shuffles as good say only that leaving at random costs.
- What luck does with so few: only moments left that lose more than about 110 bps on average could have been told.
- A few moments carry much of it: without the 5 largest moves (all five on the right side on TIME, 2024-08-05 +20.6 % and 2024-04-12 -20.0 % first) the difference falls from 288 to 104, on FIVE from 261 to 175. The middle moment says the same, smaller: +176 kept, +60 left; 75 against 57 of 100 up. 2026: 18 on TIME.
- The two groups choose the same branch in 73 moments of 100: they are not two proofs.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| Dollars still traded 12 hours after a shared fall tell the falls that come back, also on coins not used to find it | next 13 h: +253 (94) against -35 (57) bps on the 30 most traded of the time; +214 (70) against -46 (50) on five others | 2022-26, 109 moments, threshold from past ones | unknown | same weeks as the find; 5 moments make over half of it; 2026 nearly 0 on coins of the time | where to put MORE at the 12th hour, not when to leave: leaving gains +23 (36) | `falls/wait/stay.py` |

**What I would do with it:** no money. Write both branches down for each shared fall from now on (about 23 a year), beside A23's own paper watch: with 288 bps and this spread, some 60 to 70 moments, about 3 years, are needed to tell it at 2 errors from new moments alone.
**Limits:** 2020-21 says little (27 moments); ordinary cost charged for small coins in a fall, where it is higher (the same in both branches). To rerun: `mkdir -p /root/events_data` (`later/data.py` needs it), `stay.py fetch` (4 minutes), `stay.py`, `stay_after.py`.
