# Direction 7, premium: the perpetual against spot, and funding (started 2026-12-23)
**State (2026-12-24, 00:30 Paris):** one candidate, `us_buyers`, reached the bar to 2021 and passed rule 17. Its single reading (`final_us.py read`) waits for the checker, then the study session's yes. Nothing after 2021 was fetched or read.
**Variants: 87** (wave 1: 44; the look: 6; wave 2: 13; the attack's neighbours: 6; wave 3: 8; wave 4: 10). Bar at 31 to 100 variants: t 3.3. All days to 2021, after 9.5 bps a side and funding.
**Everything was rerun on the corrected `fast.py`:** no t of a result moved by more than 0.08; the gains a trade "after costs" fell by about 9 bps (the exit's cost was missing). The figures below are the corrected ones where they concern the candidate; in the table of signals t can differ by 0.04.

## What was found
| Signal | Best way, length | t | One hour late | A dollar traded, before costs | Verdict |
|---|---|---|---|---|---|
| **US buyers** (Coinbase dearer than the others), five gaps at once, buying only, 24 h: `avg24 long` | with | **3.69** | 3.11 | 93 bps | **reaches the bar** |
| The same, both ways | with | 2.83 | 2.14 | 63 | no |
| Coinbase against Kraken alone (first seen) | with | 2.97 | 2.68 | 56 | no |
| Perpetual's gap extreme AND the price just moved the same way (forced closures), 4 h | against | 1.80 | 0.13 | 37 | no: gone in an hour; the same on Binance's prices, so not Kraken's bounce |
| Deribit's gap, 24 h | with | 1.51 | 1.25 | 37 | no |
| Dollar lending rate, 24 h | with | 1.31 | 1.68 | 43 | no |
| The perpetual's own gap; its 4-hour change; the market's average gap | against | 0.3 to 1.2 | under 0.6 | under 50 | no |
| Between coins, by gap or by funding (long cheap, short dear) | against | -0.5 to 0.45 | - | 3 to 10 | no: almost nothing before costs |
| Korea's premium | - | under 0 | - | - | no |
| A rise led by spot or by the perpetual | - | 0.5 at best | - | - | no |
| Coinbase's share of the volume, with the move | with | -2.3 | - | - | no |

"An extreme gap closes and the crowd loses" is not confirmed: too weak for the cost everywhere, and wrong for US buyers, who are followed.

## The candidate, `us_buyers` (exact rule and command: `final_us.py`)
Right 56 of 100, 73 on the largest fifth of the moves; +157 bps a trade after costs; average win 1.76 times the average loss; 1.25 coin trades a day, all coins at once: about one entry every two weeks.
Sharpe 1.67, 1.48 at double cost, 1.40 one hour late; by year 2017 3.29, 2018 -0.48, 2019 0.16, 2020 1.39, 2021 2.89. Worst fall 43 %.
| Attack (`attack.py`, `at_the_time_us.py`, written before) | Result |
|---|---|
| **Rule 17: the 25 coins most traded at the time** (38 of 100 are ours) | **Sharpe 1.45, 1.16 one hour late: passes.** Our 25 on the same days and prices: 1.31, 0.99. As expected, little change: the bet is on the whole market |
| The same hours moved in time, 2,000 times | 2 in 1,000 as good; on 2018 to 2021 alone 9 in 1,000 |
| Neighbours: each number a third shorter and longer (8) | t 2.31 to 3.99, all earn at double cost and one hour late. 2018 is under 0 in 6 of 8 |
| Other neighbours (level, length, window, BTC alone) | t 2.27 to 4.53 |
| On Binance's prices | keeps 96 % |
| Without its 5, 10 best days | t 3.08, 2.49 |

**What it would be worth** (days 2018-09 to 2021, sizes chosen knowing the worst fall: flattering):
| At a 20 % worst fall | Gain a day | Of the 2 % |
|---|---|---|
| The rule alone | 0.077 % | 3.9 % |
| The bot alone | 0.229 % | 11.5 % |
| The bot with a quarter of the risk in it | 0.262 % | 13.1 % |

To come closer to 2 % it would need more independent bets: one every two weeks is the limit here, not the cost (19 bps of 186 a trade).
**Against it:** buying only was chosen after a look at the same days; 2019's 0.16 is what passes point (c), and on the coins Binance also lists 2019 is -0.02; 2018 to 2021 alone t is 2.4; it is a bet on the whole market's way, not on a coin.

## The gap as a condition for the bot's own bets (`wave3.py`, 8 variants): no gain
Leaving out the bets on the crowd's side (gap, funding, Deribit's funding) or on the other side: the bot's Sharpe falls in all 6 (2.78 to 2.19 at worst): each keeps fewer good bets.
No short while US buyers are on: 2.34 to 2.34. Longs x 1.5 as well: 2.31 to 2.38, t of the difference 0.55 (asked 3.3).
The bot is replayed here on its positions at each day's end, 9.5 bps: correlation 0.91 with its committed days, Sharpe 2.31 against 2.95 (the hourly bets' moves within the day are missing).

**Beside chance** (`wave3_random.py`: the same condition moved in time, 1,000 draws):
| Condition | Bot | With it | At random, middle | Draws as good, of 100 |
|---|---|---|---|---|
| No bet on the crowd's side, by the gap | 2.76 | 2.17 | 2.54 | 95 |
| No bet on the crowd's side, by funding | 2.76 | 2.34 | 2.60 | 94 |
| The same, Deribit's funding, all coins | 2.16 | 1.85 | 2.01 | 80 |
| The three the other way round | - | 2.35, 2.55, 1.92 | 2.55, 2.65, 2.06 | 83, 72, 86 |
| No short while US buyers are on | 2.29 | 2.29 | 2.25 | 28 |
| Longs x 1.5 as well | 2.29 | 2.36 | 2.21 | 7 |

None reaches the 1 in 100 asked. The bot's bets on the crowd's side look, if anything, better than its others: do not leave them out.

## The size of the next move (`size.py`, a measure): the gap and funding add nothing
Of the largest fifth of the moves, found by past swings alone, then with the signal added: 4 h 43.4 and 43.4 (gap), 43.2 and 43.1 (funding), 43.2 and 43.1 (US gap); 24 h 39.5 and 39.6, 39.4 and 39.3, 39.2 and 39.1. Asked: 1 more of 100.
Past swings hold it already. Gap and funding judged on 2020-10 to 2021 only (their data starts in 2020).

## What was left open (`wave4.py`, 10 variants): nothing passes
| | t | A dollar traded, before costs |
|---|---|---|
| US buyers coin by coin, long where they pay up most, 24 h / 72 h | -0.4 / 0.96 | 8.8 / 16.3 bps |
| Funding of 7 days between coins, kept a week | 0.18 | 15.5 |
| The average coin's funding of the week, 72 h, WITH the crowd | 1.26 | 453 (few trades) |
| The hour before and after the funding payment | -1.6 | 0.9 |

US buyers coin by coin: Sharpe 1.4 to 1.7 BEFORE costs, in the expected way, without betting on the market (2019 to 2021). The effect seems to exist coin by coin; the cost takes it.
Not checked: how much of it is Kraken's old last price catching up (the gap is measured on Kraken).

## Shared (`share/`, to 2021; what each is and why it can't leak: the header of `share_signals.py`)
| File | What |
|---|---|
| `signals/*.csv.gz` | 8 signals in the common format: `us_buyers` and 7 that failed |
| `gap_z_1h.csv.gz`, `funding_z_1h.csv.gz` | each coin's gap and funding, as z of 30 days, hourly and every 8 hours, from 2020: the matter for crossing 8 (a fall forced by borrowed money, or wanted) |
| `us_gap_1h.csv.gz` | the US gap, one number for the market, hourly from 2017 |

## A fault found in `fast.py` (told to the study session)
A position left empty (NaN) at a missing bar is sold and bought back in the "one bar late" figures: 4 dollars traded in place of 2 on a made case. It only makes "late" look worse (`us_buyers`: t 2.83 for 3.09). "As decided" is right.

## Not looked at
Crossing 8; forced closures entered by a limit order (direction 5); the US gap by hour of the day (left until the reading); Korea and lending at other lengths; the bot's hourly bets under condition; BitMEX (refuses us).

## Next
The checker rebuilds `us_buyers`; then the single reading, on Binance's closes and Kraken Futures' mark price in one run. The mark price's fetch could not be tried: all its days are after 2021. The run counts every price before it writes the reading down, so a failed fetch spends nothing.
