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
