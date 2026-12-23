# Direction 4: patterns and popular trading beliefs (started 2026-12-24)
**Purpose:** find whether a figure or a belief many traders act on (or its opposite) pays after costs, and is unlike what the bot holds.
**State (2026-12-24, 00:30 Paris):** rounds one and two done: 169 variants. **No candidate; nothing after 2021 read.** Round three (a longer past for the shapes) is running. The table for the operator: `FOR_THE_OPERATOR.md`.

| Round | Variants | Rules (written before) | Results |
|---|---|---|---|
| 1. 34 beliefs, 78 with their scales, both ways | 156 | `beliefs.py` | the whole table: `TABLE.md` |
| 1. Shapes found by the machine | 9 | `shapes.py` | `results/shapes.json` |
| Checks of the 2 that passed | 0 (no choice made) | `checks.py` | `results/checks.json` |
| 2. Shapes, only the trades worth their cost | 4 | `shapes2.py` | `results/shapes2.json` |
| 3. Shapes, the past of about 300 coins | 1 | `shapes3.py` | running |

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

## Shared (`share/signals/`, `share_all.py`)
The 87 signals, failed ones too, in `fast.share_signal`'s format, to 2021. `hours` is empty when a belief lasts as long as its condition. They can't leak: `beliefs.py`, `shapes.py` headers.

- `share/shape_gain.py`: the gain the shapes expect over the next 6 hours, each hour and coin, for direction 2 (a fraction; its header says why it can't leak).

## Not looked at
Elliott waves, cup and handle, wedges, harmonic figures (no agreed rule); 15 minutes; figures inside a larger-scale state; figures as a condition for another idea.
