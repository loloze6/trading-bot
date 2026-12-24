**READ THIS FIRST (other directions): the sections "Forced closures and open positions", "Step back (30 variants)" and "Forced closures, on the coins listed at each date" show how prices behaved in 2022 to 2024. Whoever will read a rule once from 2022 must not read them, nor `forced.json`, `listed.json`. Everything else stops at 2021.**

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
| all_panic (1) | **3.32** | 1.38 | 1.00 | 1.1, -0.8, 0.2, 1.7 | 199 | 0.0 | 2.26 |
| excited (2) | **3.02** | 1.46 | 1.41 | 0.6, 0.2, 1.4, 2.9 | 207 | 0.3 | 2.51 |
| panic_worst (2) | 2.54 | 1.15 | **-0.13** | 1.2, 1.7, 2.7, 2.4 | 77 | 0.0 | **3.20** |
| panic (1) | 2.13 | 1.02 | 0.67 | -0.1, -0.1, 0.7, 2.7 | 234 | 0.3 | 2.37 |
| seen (2) | 2.08 | 1.03 | 1.06 | 1.8, -0.4, 1.0, 1.8 | 291 | 1.2 | 2.48 |
| laggard (1) | 1.83 | 0.75 | -0.32 | -0.4, -0.2, -0.1, 0.4 | 31 | 0.0 | 2.67 |
| crowded (1; 2020 and 2021 only) | 1.36 | 0.96 | 0.96 | -, -, -1.0, 1.9 | 276 | 7.3 | 3.05 against 3.07 |
| small, anchor, panic_over, thin, excited_rel, winners | 0.3 to 1.3 | | | | | 0.2 to 59 | |
| fear, lottery, weekend, hurry | -0.4 to -1.9 | | | | | 48 to 88 | |
| looked_up, noticed, euphoria | -2.4 to -3.1 | | | | | 94 to 99 | |

- **all_panic is above the bar on paper and is not proposed.** It failed the check written before (Binance's closes, t 2.5 asked: 1.28). The venue is not the reason: on the same coins and hours Kraken gives 1.57 and Binance 1.63. The years are: most of its gain is 2016 and 2017 (Sharpe 1.7 and 3.5).
- **excited is above the bar** and holds on Binance (t 2.71), but it was thought of after batch 1, it only buys, hedged against the other coins it falls to t 0.47 (a good part is the whole market rising with the coin), and it adds nothing beside the bot.
- **panic_worst is the only one that adds to the bot**, positive every year, and its gain sits in the first hour after the signal: it fails the bar twice (t, delay).
- **Fees decide none of these**: gains a trade are 77 to 291 bps after costs (corrected 2026-12-24: the way out had been left out by the judge).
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
`share/panic.py`: `worst` (position in [-1, 1], 15 minutes or hours) and `hourly` (excited, all_panic, panic, seen; position in [0, 1]). Closed bars only; the header says what it needs. `share/signals/`: all 26 signals, failed ones too, in the common format (`write_signals.py`). Beside the bot in 2021 alone the candidate added nothing (2.37 to 2.36); its help is from 2018 to 2020.

## The candidate restated on the corrected judge (2026-12-24; the tables above are from before)
The judge now gives a short nothing where no funding rate is on file, and counts the way out in a trade's net.

| panic_worst15 | Before | Now |
|---|---|---|
| t / Sharpe | 3.38 / 1.69 | **3.33 / 1.67** |
| 15 minutes late, Sharpe | 0.59 | 0.56 |
| 2018, 19, 20, 21 | 0.61, 1.82, 2.36, 2.02 | 0.57, 1.76, 2.35, 2.02 |
| At 15 bps / at double cost (19) | 0.93 / 0.33 | 0.90 / 0.30 |
| Filled in the 1st minute: t; Sharpe at 15 bps; at 20 | 3.02; 0.70; -0.08 | 2.98; 0.68; -0.11 |
| Filled 5 minutes late, t | 2.07 | 2.02 |
| Net a trade, bps | 45 | 38 |

**Neighbouring settings** (`more.py near`, BRIEFS rule 11; not variants, none may replace it), corrected judge:
| Setting | Sharpe | t | 15 min late | At 15 bps |
|---|---|---|---|---|
| **as proposed** | 1.67 | 3.33 | 0.56 | 0.90 |
| fall over 2.75 h / 5.25 h (4) | 2.39 / 1.76 | 4.78 / 3.51 | 1.06 / 0.48 | 1.56 / 1.04 |
| depth 2 / 4 swings (3) | 0.66 / 1.92 | 1.32 / 3.83 | **-0.88** / 1.26 | **-0.99** / 1.56 |
| held 16 h / 32 h (24) | 1.86 / 1.55 | 3.71 / 3.09 | 0.70 / 0.46 | 1.03 / 0.82 |
| usual swing over 20 / 40 days (30) | 1.39 / 1.87 | 2.78 / 3.74 | **-0.01** / 0.86 | 0.56 / 1.11 |

Sharpe above 0.5: 8 of 8 (6 asked by the study session). My own limit (t above 1.5): 7 of 8. A small fall is not a panic: at 2 swings nothing is left 15 minutes late.

**Distance to 2 % a day:** alone 0.096 % a day at a 20 % worst fall, borrowing 3.1 times the money: 4.8 % of the way. Beside the bot the Sharpe rises from 2.65 to 3.01, **but the gain a day at a 20 % fall drops, 0.229 to 0.183 %**: the worst fall of the pair is not smaller. Daily series for the checker: `daily.csv.gz`.

**Panics by cause** (`more.py cause`, 155 panics, no choice made): gain on the account, in bps, ± its error: start 0 to 8 h UTC 45 ± 18, 8 to 16 h 17 ± 16, 16 to 24 h 36 ± 18; weekend 44 ± 15, other days 28 ± 12; BTC in panic too 22 ± 18, not 36 ± 12. All in the way expected for thin hours, none of the gaps larger than its error.

## Variants 24 to 26 (bar t 2.9): nothing
| Rule | t | What it says |
|---|---|---|
| 24 alone: a coin falling by itself, SELL | -0.97 | it does not go on falling |
| 25 habit_day: each coin's habit after a day of 2.5 swings, 635 cases | -1.70 | past habit against next case: rank correlation -0.07; shuffled coins do as well 80 times in 100 |
| 26 habit_hour: after an hour of 4 swings, 3,290 cases | -0.05 | 0.01; shuffled coins 9 times in 100 |

**A coin's habit after a very large move does not predict its next case.**

**The final read** (`final.py`, not run): Binance spot from 2022-01 and Kraken Futures' MARK price from 2022-03 in one run; both must hold; Kraken's last trades shown beside (up to 55 % of a coin's candles hold no trade). Both venues are fetched, counts only seen: 25 coins, no candle absent on Kraken.

(Both points answered below.)

## panic_worst15 is WITHDRAWN (2026-12-24): it fails on the coins of the time
The rule unchanged, on the 25 coins most traded over the 30 days before, dead ones in (`then.py`; 102 coins were in the list at some date; BRIEFS rule 17). Asked: Sharpe 0.5 and above 0 when 15 minutes late.

| | Our 25 coins | The 25 of the time |
|---|---|---|
| Sharpe / t | 1.67 / 3.33 | 1.20 / 2.35 |
| **15 minutes late, Sharpe** | 0.56 | **-0.13** |
| At 15 bps / at double cost | 0.90 / 0.30 | 0.34 / -0.31 |
| 2018, 19, 20, 21 | 0.57, 1.76, 2.35, 2.02 | 0.44, 1.24, 2.03, 1.09 |
| Net per dollar traded, bps | | ours 14.4, the others 5.1 |

A return of the price after a panic exists on both lists, but on the coins one could have picked it lasts under 15 minutes. `final.py` is not run: **2022 on stays unread, and the direction still has its one final reading.** Every other figure of this file on our 25 coins is flattered in the same way.

**Why the gain at a 20 % fall dropped beside the bot** (`then.py beside`): not because the worst days are shared (on the bot's 20 worst days the rule was in position on 19 and won on 12, +23 bps on average). The judge gives each an equal risk over the past 90 days, so a rule that slept for weeks is very large when it wakes: on 7 and 8 September 2021 it lost 8.0 and 9.6 of its usual days, inside the bot's own worst fall. With its risk taken over all its past: 0.220 % a day, against 0.229 for the bot alone.

**Data that starts after 2021 (BRIEFS rule 6):** the split (2022 to 2024 to choose, 2025-01 to 2026-08 once) was decided by the design session on the operator's autonomy, not by the operator in their own words; the study session confirmed it on 2026-12-24.

## Forced closures and open positions (variants 27 to 30, bar t 2.9; `forced.py`): nothing passes
Kraken Futures' own hourly counts, 25 coins, days to 2024-12-31 (forced closures from 2022-03, open positions from 2023-03). All bet AGAINST the move for 24 hours.

| Rule | t | Sharpe | One hour late | 2022, 23, 24 | On the mark price, t | Net a trade, bps |
|---|---|---|---|---|---|---|
| 27 forced: a coin's forced closures at 10 x usual | 0.56 | 0.34 | 0.18 | -0.6, -0.2, 1.2 | 0.31 | 12 |
| 28 forced_market: the same, all coins together | 1.13 | 0.68 | 1.00 | -1.3, 1.5, 1.3 | 1.23 | 33 |
| 29 emptied: open positions leave during a large move | 1.12 | 0.85 | 0.60 | -, 1.7, 0.6 | 1.01 | 50 |
| 30 piling: open positions pile in during a large move | -0.77 | -0.58 | -0.68 | -, 1.0, -1.7 | -0.88 | -37 |

**Does being forced add anything to the size of the move?** After an hour's move of 2 swings, gain of betting against it over the next 24 hours, mark price, bps:
| | Falls | Rises |
|---|---|---|
| with forced closures (3,271 cases) | 93 ± 37 | -80 ± 35 |
| without (22,598 cases) | 76 ± 30 | -49 ± 24 |

**No: the gaps between the two lines are inside their errors.** Falls come back and rises go on, forced or not. Nothing is seen in the first hour (8 ± 11 at most): a burst shorter than an hour is not visible in these hourly counts.

**A consequence to respect:** this table shows how prices behave after large moves in 2022 to 2024. Those years are no longer unseen for `excited` (buy after a large move either way): if it were ever a final candidate, only 2025-01 to 2026-08 would be a clean reading.

## Step back (30 variants; the next one asks t 3.3)
- **Measured:** panic, euphoria, slow attention, thin crowds, small traders, hurry, attention, past highs, winners sold early, long shots, funding, mood, lone falls, habits, forced closures, open positions.
- **What is common:** after a large move, up or down, prices rose over the next day. Only the part between coins (panic_worst15) was unlike the bot, and it lasts under 15 minutes on the coins of the time.
- **Not measured:** the rules other than panic_worst15 on the coins of the time; news and social posts; the first minutes after a forced closure (each execution is public, from 2022-03); these signals as a CONDITION for the bot's own bets (all are in `share/signals/`).
- **Proposed next, in this order:** 1. the signals as a condition for the bot's bets (cheap, the files exist); 2. forced closures by the minute, for direction 5's limit orders; 3. news, a day of downloads, last.

## `all_panic` and `excited` on the coins of the time, days to 2021 (`listed.py`; no new variant)
| Rule | On our 25: Sharpe / t | On the 25 of the time: Sharpe / t | One hour late | 2018, 19, 20, 21 | At 15 bps |
|---|---|---|---|---|---|
| all_panic | 1.38 / 3.32 (from 2016) | 0.81 / 1.62 | 0.60 | 0.5, 0.0, 0.5, 1.9 | 0.74 |
| excited | 1.46 / 3.02 | 1.45 / 2.95 | 1.13 | -0.3, 0.3, 1.5, 3.5 | 1.37 |

excited was not made by the choice of the coins (net per dollar traded: ours 87 bps, the others 87). What was said against it stays: thought of after reading the same days, long only, t 0.43 against the other coins.

## Forced closures, on the coins listed at each date (2022 to 2024)
The 25 most traded on Kraken Futures at each date, removed contracts included (339 names had candles, 81 were ever in the list), mark price. Sharpe: forced -0.09, forced_market 0.54, emptied 0.38, piling -0.25 (t -0.34 to 0.85). Nothing, as on our 25.
Kraken's servers do not all list the removed contracts, and none lists LUNA: every name was asked for one by one. Opened 90 days before at the earliest, the list starts on 2022-06-20: LUNA's fall is not in it.

## The crowd's state as a condition for the bot's own bets, days to 2021 (variants 31 to 33, bar t 3.3; `bot_bets.py`): no
The bot rebuilt bet by bet: 29,089 bets of its daily, 4-hour and hourly strategies, 2018-09 to 2021 (correlation 0.9997 with `bot_daily.csv.gz`, Sharpe 2.95 for both).

| Bets left out | How many | Won, of 100 (all bets of the same kinds) | Bot's Sharpe | t of the difference | Random removals as good, of 100 |
|---|---|---|---|---|---|
| 31: new shorts in the 24 h after a market panic | 600 | 53.0 (51.7) | 2.95 to 2.73 | -1.60 | 100 |
| 32: new shorts on a coin that just moved 3 swings on 3 x its dollars | 484 | 56.2 (51.7) | 2.95 to 2.83 | -1.61 | 99.9 |
| 33: new bets in the way of a move made by small trades | 442 | 50.5 (53.2) | 2.95 to 2.93 | -0.41 | 59 |

**The bot's shorts just after a panic, or on a coin everybody looks at, are better than its other shorts.** Its own strategies already choose there; the crowd's state takes away good bets. The opposite use (more money on them) was not written before and is not tried.

## News: closed, the trial's one sign did not hold (measures 34 to 39; `news.py`, `news_all.py`)
GDELT's 15-minute files, 8 whole months (January and July, 2018 to 2021), only counts kept. Its ready timelines refuse this host; the raw files answer (8 seconds for a day of news: about 35 minutes for the trial, 3 hours for the four years).

**The trial's answer (2026-12-24, 23,472 files, 199 days with every look-back):** crypto is 2.4 of 1,000 articles, 270 to 950 a day.
| Measure, t in the way written before | Next 4 h | Next 24 h |
|---|---|---|
| Attention of the press, whole market (more articles, then a rise) | 1.17 | **1.71** (2.69 without the price terms; 48 bps for a usual change) |
| Tone, whole market (bad tone, then a rise) | -0.01 | -0.12 |
| Attention on one coin against the others | -0.32 | -0.42 |

Above the 1.5 written, so the rest is read; by luck alone that happens about 1 time in 3. Tone says nothing. **The clean test is the 40 other months** (`news_all.py`, committed before they were fetched): the same measure, t 2.5 asked.

**The clean test's answer (2026-12-24, the 40 other months, 1,133 days with every look-back, no day missing): NOT REAL. t 1.43 where 2.5 was asked.** `judge` is not run, variant 40 is not used, no result of a rule was seen.
| Attention of the press, whole market, next 24 h | Trial, 8 months | Test, 40 other months |
|---|---|---|
| t in the way written | 1.71 | **1.43** |
| t without the price terms | 2.69 | 1.71 |
| Rise for a usual change | 48 bps | 20 bps |

The five others on the same months: t -0.62 to 1.34. The sign is the same and less than half as large. The test does not prove that there is nothing: about -7 to 48 bps stay possible. An effect of 20 bps for the whole market would be one long or short bet a day on everything, against 19 bps of costs for a full turn: not a book of its own even if true.

## Step back (39 tries; the next one is 40, bar t 3.3)
- **No candidate.** The direction's one final reading of 2022 on is not used.
- **What the direction showed:** the crowd's states can be seen in prices and volumes, but what follows them is a rise of the whole market (long only), or lasts under 15 minutes on the coins of the time, or is already in the bot's own bets.
- **Not measured:** what traders write themselves (posts, chats). News is what the press writes, often after the move. Also not tried: more money on the bot's shorts after a panic (seen on the same days, so it needs days not yet read).
- **Free sources tried for it, 2018 dates (2026-12-24, 01:55 UTC):** BitMEX's public chat refuses this host (403), left there; the Reddit archive (arctic-shift) answers "Technical difficulties" to 5 requests of 5; Hacker News answers, but its readers are not the coins' traders.
- **The one retry (2026-12-24, 08:00 Paris), on 2023 and 2018 dates:** still down. The archive's own front page is a "Technical difficulties" page dated 2026-12-21, saying it will be down "for the next few days or weeks": the fault is on its side, not a refusal of this host.

## Direction 3 stops here (2026-12-24, 08:00 Paris; agreed with the study session)
No candidate after 39 tries. The final reading was never used: no result of a rule from 2025 on was read. **Posts and chats are NOT MEASURED, not refuted.** If the archive comes back, the test to write (rule 18): posts and comments counted by the hour in the coins' forums, 8 trial months then the others, 2022 to 2024 as the main set, 2018 to 2021 beside, measures and bar committed before the first download; `news.py` and `news_all.py` are the model.
