# Direction 4: patterns and popular trading beliefs (started 2026-12-24)
**Purpose:** find whether a figure or a belief many traders act on (or its opposite) pays after costs, and is unlike what the bot holds.
**State (2026-12-24, 01:00 Paris): closed.** Five rounds, 175 variants. **No candidate; nothing after 2021 read.** The table for the operator: `FOR_THE_OPERATOR.md`.

| Round | Variants | Rules (written before) | Results |
|---|---|---|---|
| 1. 34 beliefs, 78 with their scales, both ways | 156 | `beliefs.py` | the whole table: `TABLE.md` |
| 1. Shapes found by the machine | 9 | `shapes.py` | `tables/shapes.json` |
| Checks of the 2 that passed | 0 (no choice made) | `checks.py` | `tables/checks.json` |
| 2. Shapes, only the trades worth their cost | 4 | `shapes2.py` | `tables/shapes2.json` |
| 3. Shapes, the past of about 300 coins | 1 | `shapes3.py` | `tables/shapes3.json` |
| 4. Shapes, coin against coin, traded slowly | 2 | `shapes4.py` | `tables/shapes4.json` |
| 5. rel24 with orders that wait | 3 | `rel24_fills.py` | `tables/rel24_fills.json`, `tables/rel24_fills_kraken.json` |

Bar: t 3.6 (up to 300 variants). Tests on made-up prices: cutting later bars changes no earlier signal; random prices give the machine nothing, a planted pattern is found.

## Round one: the beliefs (to 2021, 9.5 bps a side, funding)
| Answer | Which |
|---|---|
| Passes the bar | turn of the month (t 3.63): **not kept**, below |
| Real before costs, too small for the fee | 1 h: engulfing, **the opposite way** (Sharpe 1.11 after costs); inside bar, **the opposite way** (0.71); breakout with volume (0.97) |
| The bounce of thin trades | crossing a round number at 1 h, faded: Sharpe 1.75, negative one hour late and on Binance |
| Too few cases to tell | halving (2 in these years), sell in May, September/October, Christmas, Friday 13th; head and shoulders at 1 day (8) |
| Nothing at the bar | the 67 others (failing the bar is not proof of nothing): double tops, head and shoulders, triangles, flags, Fibonacci, hammer, doji, RSI, MACD, moon, CME gaps, alt season... |

- **No belief in a return pays**: RSI over 70 / under 30 and Bollinger bands lose at 4 h and 1 day, supports at 1 h and 4 h (t -2 to -4.9). Those who follow (golden cross, breakouts, squeeze at 4 h: t 2.8 to 3.2) are nearer the truth, but this is the trend the bot holds already: beside it, no gain (2.65 to 2.60-2.74).
- **Fibonacci:** 38.2, 50 and 61.8 % give no clear order (t 1.6, 2.2, 1.1 at 1 h), and the gain is gone one hour late.
- Expected before: reversal rules gain before costs at 1 h. Wrong: only fading the candles does.

## The two that passed, checked
| | Kraken | Binance | Neighbours | Double cost | Verdict |
|---|---|---|---|---|---|
| Shapes alike, 1 h | t 4.65; late 1.25 | **t 2.27**; late 0.53 (Kraken on the same days: 3.58) | 6 of 6 above 0 | 0.76; Binance -0.54 | fails: worth 27 bps a trade on Binance, 19 paid |
| Turn of the month | t 3.63; late 1.04 | **t 2.85** | 3 of 3 above 0 | 1.40 | fails: also a long-only bet in rising years. The date is the best of 28 starts, but its own part has t 2.35 (2.5 asked) |

**What stays:** the shapes say something real on both venues (timing t 7.8 and 6.1 before costs; 6.5 and 5.0 one hour late; past outcomes dealt at random, 5 deals: 0.9 on average, 2.1 at most). The cost takes it.

## Round two: only the shapes worth their cost (asked: t 3.6 on both venues)
| Variant | Kraken: t, one bar late, after costs | Binance: t, one bar late, before / after costs | Passes |
|---|---|---|---|
| pay6: every 6 h, gain expected over 19 bps | 4.68, 1.38, 34 bps | 2.68, 0.74, 30 / 11 bps | no |
| pay1: read every hour | 5.91, 1.63, 18 bps | 1.01, 0.68, 22 / 3 bps | no |
| large1: only before large moves | 5.47, 2.05, 53 bps | 1.87, 1.47, 42 / 23 bps | no |
| volume1: with the volumes' shape | 3.29, 0.87, 13 bps | 1.90, 0.42, 22 / 3 bps | no |

- The two venues part again: three pass on Kraken's thin prices, none on Binance's. Kraken alone would have fooled us.
- Expected: t about 3 on Binance, the hourly look helping most. Wrong: looking every hour trades nearly three times more for a smaller gain.
- Waiting for large moves does what was hoped for the gain a trade (22 to 42 bps before costs), on 8 trades a day instead of 22: too few to be sure.

## Round three: does a longer past help? No (`shapes3.py`; 25 coins most traded at the time, 2018-08 to 2021, Binance)
| Past to compare with | Ranks what follows (0 = chance) | A dollar traded, before 9.5 bps | t | One bar late |
|---|---|---|---|---|
| 308 coins, dead ones in (585,424 shapes) | 0.054 | 12.0 bps | 2.10 | 1.50 |
| our coins only (63,476 shapes) | 0.040 | 13.0 bps | 2.34 | 2.37 |

Written before: it helps if it ranks better AND earns more. It ranks a little better and earns no more: **more past is not what is missing**. And our 25 coins do not flatter the shapes: the other coins earn as much (12.7 against 10.9 bps).

## Round four: coin against coin, traded slowly (`shapes4.py`; asked: t 3.6 on both venues)
| Variant | Binance: before costs, after (t), a dollar traded | Kraken: the same | Passes |
|---|---|---|---|
| rel6 | 2.94, -4.39 (-8.1), 4.7 bps | 4.26, -0.16 (-0.3), 8.3 bps | no |
| **rel24** | **3.04, -0.48 (-0.9), 9.1 bps** | 2.93, 1.15 (2.5), 15.7 bps | no |

rel24 is worth 9.1 bps a dollar traded where 9.5 is paid. It keeps its strength an hour late (timing t 5.6, then 5.4), so it can wait for its price: at the maker cost, if every order were filled, Sharpe 2.25 on Binance. Tried in round five. Unlike the bot (correlation 0.11).

## Round five: rel24 with orders that wait: no (`rel24_fills.py`; the 25 coins most traded at the time, 2018-08 to 2021; asked: t 3.6 on both fills)
At market: 10.0 bps a dollar traded, 9.5 paid, t 0.0.
| Each hour an order waits | t, a tick beyond | t, 20 bps beyond | t, as Kraken filled in 2022 (for information, one draw) | Filled, a tick / 20 bps | 24 h later, a tick: filled / missed |
|---|---|---|---|---|---|
| near: at the best price; if not filled, waits again | 2.41 | -8.14 | -2.84 | 91 / 73 % | -3 / +126 bps |
| near2: the same, at market the third hour | 2.43 | -7.28 | -2.64 | 91 / 75 % | -3 / +124 bps |
| half: half a usual hourly move away | **4.45** | -4.50 | 0.54 (one hour late -0.13) | 41 / 31 % | -72 / +58 bps |

- **None passes on both fills.** `half` passes on the kind fill alone; with the fills Kraken would likely have given it earns nothing.
- Why: the orders not filled are the good ones. What the market lets us have goes on against us; what it refuses leaves in our way. The fee saved (about 7 bps) is lost there.
- Being patient is not enough: rel24 is as good an hour later on average, but not on the orders that filled.
- The 20 bps fill is severe by construction (about 20 bps a fill on prices nobody can predict): the truth is between the two, near the Kraken column. Only real small orders would measure it better.

## Step back
| Aspect | Measured? |
|---|---|
| The way the beliefs say, and the opposite, at 1 h, 4 h, 1 day | yes |
| Shapes: which are taken, how often, how much past, alone or against the others | yes: real, 9 to 13 bps a dollar traded, the cost takes it |
| The cost: limit orders on rel24 | yes: the missed orders take back the fee saved |
| Shapes beside the other signals | no: direction 2 (`share/shape_gain.py`) |
| Figures inside a larger-scale state (crossing 10); figures of volume alone; 15 minutes | no |

## Shared (`share/signals/`, `share_all.py`)
The 87 signals, failed ones too, in `fast.share_signal`'s format, to 2021. `hours` is empty when a belief lasts as long as its condition. They can't leak: `beliefs.py`, `shapes.py` headers.

- `share/shape_gain.py`: the gain the shapes expect over the next 6 hours, each hour and coin, for direction 2 (a fraction; its header says why it can't leak).
- `share/signals/rel24.csv.gz`: round four's rel24 on Binance's candles (position by hour and coin, rounded to 0.1).

## Not looked at
Elliott waves, cup and handle, wedges, harmonic figures (no agreed rule); 15 minutes; figures inside a larger-scale state; figures as a condition for another idea.
