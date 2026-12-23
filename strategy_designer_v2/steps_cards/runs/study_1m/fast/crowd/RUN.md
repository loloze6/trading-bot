# Crowd: do people's known errors pay? (direction 3, started 2026-12-24)

Branch `study-1m-crowd-20261223`. Rules, bar and boundaries: `../BRIEFS.md`. Nothing after 2021-12-31 is read.

## The theory, ranked by what our data can show to 2021
| Error | Who makes it, who is paid | Trace | Over | Rule in `crowd.py` | Data to 2021 |
|---|---|---|---|---|---|
| Panic, overreaction | holders selling at any price; the patient buyer | a fast large fall on large volume, then a return | hours to 1 day | panic, all_panic | good |
| Euphoria | late buyers; the seller | a fast large rise on large volume, then a return | hours to 1 day | euphoria | good |
| Slow attention | those who watch BTC only; the quick one | a coin late on BTC's move | hours | laggard | good |
| Thin crowd | whoever trades when nobody is there | a move without volume, or of the weekend, then a return | 1 day | thin, weekend | good |
| Small traders late | small accounts chasing | many small trades after a move | 1 day | small | good (Binance) |
| Impatience | those who cross the spread | bought share far from usual | 1 day | hurry | good (Binance) |
| Attention peak | newcomers | trades or page views at 3 x usual after a rise | 3 days | noticed, looked_up | good; views 8 coins |
| Anchoring on the past high | those who find it "too high" | slow rise near the high | days | anchor | good |
| Winners sold early | holders taking a small gain | the coins with holders in gain go on | days | winners | good |
| Love of long shots | gamblers | coins with recent extreme days do worse after | days | lottery | fair |
| Crowded longs | borrowers | high funding, then a fall | days | crowded | from 2020 |
| Mood | everybody | index at an extreme, then a return | days | fear | from 2018-02 |
| Forced closures, open positions | borrowers | closures in a burst | minutes to hours | not read: rule 6 | none before 2022 |

Hourly trades, dollars and hurried buying are Binance spot's (`fetch_hours.py`, 20 coins, from 2017-08): another crowd than Kraken's, larger.

**Expected before the first run:** panic and all_panic the most likely to earn before costs; most of the others nothing. If none passes, the reading says which error leaves a trace before costs, and that decides the next batch.

## Results, days to 2021 (2026-12-24). 20 variants so far, bar t 2.9
Batch 2 was written after reading batch 1, so on the same days: its figures are flattered.

| Rule (batch) | t | Sharpe | One hour late | Sharpe 2018, 19, 20, 21 | Net a trade, bps | Random times as good, of 100 | Bot's 2.65 with a quarter of the risk in it |
|---|---|---|---|---|---|---|---|
| all_panic (1) | **3.32** | 1.38 | 1.00 | 1.1, -0.8, 0.2, 1.7 | 208 | 0.0 | 2.26 |
| excited (2) | **3.02** | 1.46 | 1.41 | 0.6, 0.2, 1.4, 2.9 | 217 | 0.3 | 2.51 |
| panic_worst (2) | 2.54 | 1.15 | **-0.13** | 1.2, 1.7, 2.7, 2.4 | 84 | 0.0 | **3.20** |
| panic (1) | 2.13 | 1.02 | 0.67 | -0.1, -0.1, 0.7, 2.7 | 243 | 0.3 | 2.37 |
| seen (2) | 2.08 | 1.03 | 1.06 | 1.8, -0.4, 1.0, 1.8 | 301 | 1.2 | 2.48 |
| laggard (1) | 1.83 | 0.75 | -0.32 | -0.4, -0.2, -0.1, 0.4 | 38 | 0.0 | 2.67 |
| crowded (1; 2020 and 2021 only) | 1.36 | 0.96 | 0.96 | -, -, -1.0, 1.9 | 276 | 7.3 | 3.05 against 3.07 |
| small, anchor, panic_over, thin, excited_rel, winners | 0.3 to 1.3 | | | | | 0.2 to 59 | |
| fear, lottery, weekend, hurry | -0.4 to -1.9 | | | | | 48 to 88 | |
| looked_up, noticed, euphoria | -2.4 to -3.1 | | | | | 94 to 99 | |

- **all_panic is above the bar on paper and is not proposed.** It failed the check written before (Binance's closes, t 2.5 asked: 1.28). The venue is not the reason: on the same coins and hours Kraken gives 1.57 and Binance 1.63. The years are: most of its gain is 2016 and 2017 (Sharpe 1.7 and 3.5).
- **excited is above the bar** and holds on Binance (t 2.71), but it was thought of after batch 1, it only buys, hedged against the other coins it falls to t 0.47 (a good part is the whole market rising with the coin), and it adds nothing beside the bot.
- **panic_worst is the only one that adds to the bot**, positive every year, and its gain sits in the first hour after the signal: it fails the bar twice (t, delay).
- **Fees decide none of these**: gains a trade are 80 to 300 bps against 19 paid.
- The predictions that were wrong: a rush of buyers is not followed by a fall, nor is a peak of attention. The rise goes on.

## Shown to be wrong or not looked at yet
Not looked at: how soon after the signal panic_worst must act (15-minute candles), open positions and forced closures (rule 6), news (400,000 files), social posts.

## The panic, read every 15 minutes (variants 21 to 23; Binance's 15-minute closes, 20 coins)
When the average coin fell 3 of its swings over 4 hours: LONG the coins that fell most against their own swing, SHORT those that fell least, 24 hours. The error: in fear people sell what falls fastest, whatever it is worth.

**How long the gain lasts** (the hourly rule, entered late): Sharpe 1.10 at once, 0.68 after 15 minutes, 0.33 after 30, 0.05 after 45, -0.11 after 60.

| Variant | t (bar 2.9) | Sharpe | 15 min late | 2018, 19, 20, 21 | Filled in the 1st minute: at 9.5 / 15 / 20 bps | Bot's 2.65 becomes | |
|---|---|---|---|---|---|---|---|
| **21 worst**: new ranks at each bar of panic | **3.38** | 1.69 | 0.59 | 0.6, 1.8, 2.4, 2.0 | 1.52 (t 3.02) / 0.70 / -0.08 | **3.01** | **final candidate** |
| 22 first: ranks of the first bar kept | 2.67 | 1.34 | 0.63 | 1.2, 1.4, 1.1, 1.7 | 1.27 / 0.84 / 0.45 | 2.86 | fails the bar |
| 23 ends: only the two extreme quarters | 3.05 | 1.53 | 0.64 | -0.1, 1.3, 2.4, 2.3 | 1.36 (t 2.70) / 0.46 / -0.39 | 2.95 | fails the fill checks |

Random times as good: 0 of 100 for the three. Correlation with the bot 0.07. Without any one coin t stays between 2.95 and 3.77; without its 5 best days 2.25 (filled in the 1st minute). In position on 349 days.

**What speaks against it:** the cost. It is gone at 20 bps, and a panic is when books are thin; the cost of those minutes on Kraken Futures is not measured. 5 minutes late t is 2.07. It is the best of 23 tries, a refinement of a rule already seen on the same days.
2 % of the trades found no price in the minute and were counted without a cost of waiting.

**State: `final.py` is written and proven on 2021, not run on 2022 on. Waits for the study session's answer.**

## Shared with the other directions
`share/panic.py`: `worst` (position in [-1, 1], 15 minutes or hours) and `hourly` (excited, all_panic, panic, seen; position in [0, 1]). Closed bars only; the header says what it needs. Beside the bot in 2021 alone the candidate added nothing (2.37 to 2.36); its help is from 2018 to 2020.
