# Direction 8, size (started 2026-12-23, 23:58 Paris)
Question: the size of a move is easier to forecast than its way: can it be turned into money? Everything below stops at 2021-12-31; nothing later was fetched or read.

## State (2026-12-24, 00:22 Paris)
**Variants tried: 101. None passes the bar** (t 3.6 for that number, on the 25 coins). One lead, below, holds on coins it was not found on.
| Test | Variants | Asked | Best t (25 coins) | Answer |
|---|---|---|---|---|
| 1. Two stop orders around the price, 1, 4, 24 h, followed or faded, by size expected (`breaks.py`) | 54 | 3.3 | 0.25 | failed; 2019 to 2021 only (the shared forecast has no value on Binance in 2018) |
| 2. The same after a calm or in agitation, against the coin's own usual swing; range before the European or US open (`states.py`) | 22 | 3.3 | 2.44 | failed; after a calm breaks go on |
| 3. "After a calm" on 124 other coins, and on 2016-2017 (`elsewhere.py`) | 3 | 2; Sharpe 0.5 | - | coins failed (t 0.96), years held (Sharpe 1.47) |
| 4. Fading breaks in agitation without protection (`sign.py A`) | 8 | 3.3 | 1.52 (2.29 with a resting order) | failed; a trade lost up to 246 % |
| 5. No order at a level: the state gives the WAY (`sign.py B`) | 12 | 3.3 | 2.59 Kraken, 2.69 Binance | failed; the lead |
| 6. The lead on 124 other coins; its smooth version (`sign2.py`) | 2 | 2 on the others; 3.6 | 2.34 (smooth) | **others held: t 3.55** |

## What was learnt
1. **A size alone brings nothing.** On minutes whose way is drawn at random (same sizes) stop orders lose their costs: 75 of the 76 variants of tests 1 and 2 have a Sharpe under 0.25, none a t over 0.8. The money can only come from a tie between one move and the next.
2. **The size decides that tie.** After a calm (the last day's swing in the lowest fifth beside the coin's usual one) a move goes on; in agitation (highest fifth) it comes back. Calm > all > agitated in all three samples of test 3. It is the reverse of the first idea ("follow the break when a large move is expected").
3. **Stop orders lose 7 to 26 bps a trade to the fill** (the worse of the level and the next minute), beside 19 of fees. A protection in agitation loses more: the price crosses both ways.

## The lead: STATE SIGN (`sign2.py`, `signal(C, "ends")`)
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
Buying falls in agitation as a bet of its own (shared with direction 3, panic); one list of the most traded coins, ours included; entries at a resting order (direction 5); the holding time by size; the size expected as a filter for other directions' signals.

## Next
One precise candidate on the coins that could be traded, its rule written before; then the question of its single reading of 2022 on.
