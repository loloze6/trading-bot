# Direction 8, size (started 2026-12-23, 23:58 Paris)
Question: the size of a move is easier to forecast than its way: can it be turned into money? Everything below stops at 2021-12-31; nothing later was fetched or read.

## State (2026-12-24, 00:26 Paris)
**Variants tried: 107. One passes the bar to 2021: FALLS IN AGITATION (`falls.py`).** Not found yet: the checker has not rebuilt it, and 2022 on has not been read (waits for the study session's yes).

## The candidate
Every 4 hours, for each coin: if its last 24 hours moved much more than its usual (the highest fifth of the year before) AND it fell, buy a piece sized by the fall; each piece is held 24 hours. Never sells short. Market orders.
| To 2021, after 9.5 bps a side and funding | bps per dollar traded | Sharpe | t (asked 3.6) | 4 h late | Double cost | Years up |
|---|---|---|---|---|---|---|
| **25 coins, Kraken, 2016 to 2021** | 125.7 | **1.85** | **4.40** | 1.71 | 1.69 | 6 of 6 |
| 25 coins, Binance, from 2018 | 112.6 | 1.82 | 3.61 | 1.58 | 1.63 | 4 of 4 |
| 124 other coins, Binance | 105.2 | 1.69 | 3.38 | 1.51 | 1.53 | 4 of 4 |

Kraken: 0.83 trade a day, right 75 times in 100, 423 bps a trade after costs (the exit's cost missing, about 10), win 1.8 times the loss; 0.12 % of the account a day with 6.5 % of the money at work; worst fall 21 %; correlation with the bot -0.01; a quarter of the risk in it: 2.65 becomes 2.69 (Binance 2.75).
| Attack (Kraken / Binance) | Result |
|---|---|
| A fall without agitation (control) | t -0.36 / -0.09: nothing |
| Agitation after a rise, bought (control) | t 1.41 / 0.17: little |
| The same positions at random days | gain 284 % against 47 % on average, 0 of 1,000 draws above / 182 against 12, 0 |
| The market's own return taken out | t 2.93 / 3.14 (it carries 0.13 of the market) |
| Without the 10 best days; the 5 best coins | t 3.21, 3.34 / 2.21, 2.96 |
| 20, 30 bps a side | t 3.99, 3.59 / 3.18, 2.77 |
| Coins up | 17 of 17 / 20 of 20 |
| 8 neighbours | Sharpe 1.59 to 2.00 / 1.35 to 2.01 |

**What it pays in a panic** (`paid.py`; the rule asked for a Sharpe over 1 at the worst price of the first minute): on top of 9.5 bps a side
| | Spot, from 2018 | Perpetual, from 2020-04 |
|---|---|---|
| As judged | 1.80 | 2.35 |
| 1, 5 minutes later | 1.76, 1.73 | 2.31, 2.30 |
| Every order at the worst price of 1 minute; of 5 | 1.45; 0.93 | 1.94; 1.39 |

**Years never used before** (`before2016.py`, rule written before: Sharpe over 0.5 and more than 90 of 100 random draws; Bitfinex, BTC and LTC, 2013-11 to 2015): **supports it.** Sharpe 0.89 (t 1.30, two coins only), 0.91 one bar late, 73.7 bps a dollar, 32 random draws of 1,000 above. In 2014, when the two coins lost, it won 26 %. Controls: a fall without agitation -1.34, a rise in agitation 0.14.

**Against it:** it buys, and these were mostly rising years: part of the t is the market (2.9 to 3.1 without it). The big days are few (March 2020, May 2021). It was the 5th of 5 parts of a lead, looked at after the lead was read; the 124 other coins had been used by that lead too. Kraken Futures' own spread and depth in a panic were not measured (Binance's minutes stand in).
The final command: `VENV_PYTHON falls.py final` (one read, `fast.panel("1h", final="size_falls_in_agitation")`; its path was tried on 2021 alone). Pass mark: Sharpe at least 0.5, still earning one bar late.

| Test | Variants | Asked | Best t (25 coins) | Answer |
|---|---|---|---|---|
| 1. Two stop orders around the price, 1, 4, 24 h, followed or faded, by size expected (`breaks.py`) | 54 | 3.3 | 0.25 | failed; 2019 to 2021 only (the shared forecast has no value on Binance in 2018) |
| 2. The same after a calm or in agitation, against the coin's own usual swing; range before the European or US open (`states.py`) | 22 | 3.3 | 2.44 | failed; after a calm breaks go on |
| 3. "After a calm" on 124 other coins, and on 2016-2017 (`elsewhere.py`) | 3 | 2; Sharpe 0.5 | - | coins failed (t 0.96), years held (Sharpe 1.47) |
| 4. Fading breaks in agitation without protection (`sign.py A`) | 8 | 3.3 | 1.52 (2.29 with a resting order) | failed; a trade lost up to 246 % |
| 5. No order at a level: the state gives the WAY (`sign.py B`) | 12 | 3.3 | 2.59 Kraken, 2.69 Binance | failed; the lead |
| 6. The lead on 124 other coins; its smooth version (`sign2.py`) | 2 | 2 on the others; 3.6 | 2.34 (smooth) | **others held: t 3.55** |
| 7. Whose move comes back: the market's, the coin's own, falls only (`parts.py`) | 5 | 3.6 | **4.39** (falls); market 3.35; own -3.08 | **falls passes**; the coin's own part does NOT come back, so it cannot be hedged |
| 8. The candidate on 2013 to 2015 (`before2016.py`) | 1 | Sharpe 0.5 | - | held: Sharpe 0.89 |

## What was learnt
1. **A size alone brings nothing.** On minutes whose way is drawn at random (same sizes) stop orders lose their costs: 75 of the 76 variants of tests 1 and 2 have a Sharpe under 0.25, none a t over 0.8. The money can only come from a tie between one move and the next.
2. **The size decides that tie.** After a calm (the last day's swing in the lowest fifth beside the coin's usual one) a move goes on; in agitation (highest fifth) it comes back. Calm > all > agitated in all three samples of test 3. It is the reverse of the first idea ("follow the break when a large move is expected").
3. **Stop orders lose 7 to 26 bps a trade to the fill** (the worse of the level and the next minute), beside 19 of fees. A protection in agitation loses more: the price crosses both ways.

## The first lead, replaced by the candidate: STATE SIGN (`sign2.py`, `signal(C, "ends")`)
Every 4 hours, for each coin: the move of the last 24 hours in its usual moves (30 days), cut at 1; bet WITH it in calm, AGAINST it in agitation, nothing between; held 24 hours (mean of 6 signals). Market orders.
| Days to 2021 | Earned per dollar traded (paid 9.5) | Sharpe | t | One bar (4 h) late | Double cost | Years up |
|---|---|---|---|---|---|---|
| 25 coins, Kraken, from 2016 | 37.8 bps | 1.09 | 2.59 | 0.93 | 0.69 | 6 of 6 |
| 25 coins, Binance, from 2018 | 34.0 | 1.36 | 2.69 | 1.06 | 0.85 | 4 of 4 |
| **124 other coins, never used before**, dead ones included | 44.2 | **1.78** | **3.55** | 1.51 | - | 4 of 4 |

Beside the bot: correlation -0.16 (Kraken); a quarter of the risk in it: 2.65 becomes 2.66 (Binance 2.72). Right 50 times in 100. The 9 neighbours all earn (Sharpe 0.55 to 1.65).
**Against it** (`attack.py`):
- the money comes from agitation, mostly from BUYING after a fall: longs 154 points of 199 on the others; on the 25 coins the shorts lose 17. The calm side gives nothing on the others (t 0.22).
- it lasts a day: 8 hours late Sharpe 0.6 to 1.0, 24 hours late it loses;
- without its 10 best days t is 2.4 on the others, 1.2 on the 25; without the 5 best coins 3.0 and 1.3;
- at 20 bps a side 1.3 and 0.75;
- the other coins share the same days as the 25: they prove it is not a choice of coins, not that it is not these years.

## How it is checked
`orders.py test` (fills by hand; same days as fast.py, correlation 0.99); `leak.py` (the future changed, nothing before moves); ways at random; the lead rebuilt with other accounting (`attack.py`: t 3.68 against 3.55).
In the headers written before 00:10 Paris I had put guessed clock times; replaced by "the commit's".

## Not looked at
Kraken's own spread and depth in a panic; entries at a resting order (direction 5); the holding time by size; the size expected as a filter for other directions' signals.

## Next
The checker's rebuild, then the single reading of 2022 on if the study session says yes. Meanwhile: the holding time by size, without touching the candidate.
