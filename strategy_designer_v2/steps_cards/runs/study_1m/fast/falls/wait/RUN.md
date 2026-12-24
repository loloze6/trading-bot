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
