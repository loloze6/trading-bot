# Direction 7, premium: the perpetual against spot, and funding (started 2026-12-23)
**State:** one candidate reached the bar to 2021 and survived its author's attack; its single reading (2022 to 2026-08) waits for the study session's yes. Nothing after 2021 was fetched or read.
**Variants: 87** (wave 1: 44; the look: 6; wave 2: 13; the attack's neighbours: 6; wave 3: 8; wave 4: 10). Bar at 31 to 100 variants: t 3.3. All days to 2021, after 9.5 bps a side and funding.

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
Right 56 of 100; +166 bps a trade after costs; 1.25 trades a day (all coins at once: about 1 decision every 2 weeks); Sharpe 1.67; by year 2017 3.29, 2018 -0.48, 2019 0.16, 2020 1.39, 2021 2.89.
Beside the bot: correlation 0.25, Sharpe 2.65 to 2.77 with a quarter of the risk.
| Attack (`attack.py`, written before) | Result |
|---|---|
| The same hours moved in time, 2,000 times | 2 in 1,000 as good; on 2018 to 2021 alone 9 in 1,000 |
| 6 neighbours (level, length, window, BTC alone) | t 2.27 to 4.53 |
| On Binance's prices | keeps 96 % |
| Without its 5, 10 best days | t 3.08, 2.49 |
| 2, 4, 8, 12 hours late | t 3.02, 2.74, 2.45, 3.16 |

**Against it:** buying only was chosen after a look at the same days; 2019's 0.16 is what passes point (c), and on the coins Binance also lists 2019 is -0.02; 2018 to 2021 alone t is 2.4; it is a bet on the whole market's way, not on a coin.

## The gap as a condition for the bot's own bets (`wave3.py`, 8 variants): no gain
Leaving out the bets on the crowd's side (gap, funding, Deribit's funding) or on the other side: the bot's Sharpe falls in all 6 (2.78 to 2.19 at worst): each keeps fewer good bets.
No short while US buyers are on: 2.34 to 2.34. Longs x 1.5 as well: 2.31 to 2.38, t of the difference 0.55 (asked 3.3).
The bot is replayed here on its positions at each day's end, 9.5 bps: correlation 0.91 with its committed days, Sharpe 2.31 against 2.95 (the hourly bets' moves within the day are missing).

## What was left open (`wave4.py`, 10 variants): nothing passes
| | t | A dollar traded, before costs |
|---|---|---|
| US buyers coin by coin, long where they pay up most, 24 h / 72 h | -0.4 / 0.96 | 8.8 / 16.3 bps |
| Funding of 7 days between coins, kept a week | 0.18 | 15.5 |
| The average coin's funding of the week, 72 h, WITH the crowd | 1.26 | 453 (few trades) |
| The hour before and after the funding payment | -1.6 | 0.9 |

US buyers coin by coin: Sharpe 1.4 to 1.7 BEFORE costs, in the expected way, without betting on the market (2019 to 2021). The effect seems to exist coin by coin; the cost takes it.
Not checked: how much of it is Kraken's old last price catching up (the gap is measured on Kraken).

## Shared (`share/`)
`us_gap_1h.csv.gz`: the US gap, one z for the market, hourly to 2021 (unit, use and "why this can't leak" in `share/make_us_gap.py`). For direction 2 (learning).

## Not looked at
Forced closures entered by a limit order (direction 5); the US gap by hour of the day; the size of the next move given the gap (direction 8); Korea and lending at other lengths; the hourly bets of the bot under condition; BitMEX (refuses us).

## Next
The single reading of `us_buyers` (`final_us.py read`), only on the study session's yes. If it fails, the direction has no other candidate.
