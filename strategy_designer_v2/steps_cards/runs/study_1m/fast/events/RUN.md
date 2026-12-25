# Direction 6: dated events (started 2026-12-23 23:59 Paris)

**State: nothing found. 32 variants; one passed its bar (long from Friday 08:00 to Saturday 08:00 UTC) and was refused as a candidate by the study session. See "State and count" at the end.**

Question: does the price move in a predictable way around events known in advance, or published at a known second, and does it pay after costs?

## Rules, written before any price was read (2026-12-24, committed 00:05 Paris)
**When an event counts.** A notice: the millisecond of its `publishDate`. A coin's opening on another exchange: the minute of its first trade there (what was announced before it is not used).
A scheduled date (central bank, inflation, jobs, options expiry): known a year ahead; its result, only from its hour on.

**Prices.** Binance spot, public archive, removed pairs included (`fetch_bars.py`, 15 minutes; one-minute bars around each event). A coin with no USDT pair: its BTC pair times BTC. The first 24 hours after a coin's own opening are left out, except where the event is that opening.
**Entry.** "One minute after": the opening price of the first minute that starts at least 60 seconds after the event. "One hour after": the same, 60 minutes later (this is the "one bar late" of the bar).
**Costs.** 9.5 bps each way; beside it 20 bps each way, since most of these coins are thinner than ours.
**Measure for each kind:** number of cases, by year; the move in the 24 h and 1 h before; in the first minute; then 1, 4, 24, 72 h from each entry; the same less BTC's move (what is the event's, not the market's); the share right; and a comparison with the same coins at random dates (7 to 60 days away, 20 draws a case).
**t.** Cases of one day are averaged first, so that ten coins in one notice count once.
**Under 20 cases: said so, not judged.**
**Judge.** The kinds whose main bet reaches t 2 in the event table go to `fast.py` (`panel_from`, all coins of the kind) for the bar of the brief.

**The main bet of each kind, its way written before.** One each: these are the variants.
| # | Kind | Bet | Why |
|---|---|---|---|
| 1 | Binance will list a coin already traded elsewhere: the notice | long 4 h | new buyers, not all there in the first minute |
| 2 | that coin once open on Binance | short from 1 h after the opening, 72 h | the buyers of the news have bought; early holders sell |
| 3 | Binance futures contract on a coin already on its spot: the notice | long 4 h | attention |
| 4 | the same contract | short from 24 h after the notice, 72 h | selling short becomes possible |
| 5 | margin or isolated margin opened on a coin | long 4 h | buying with borrowed money becomes possible |
| 6 | Binance will delist a coin: the notice | short 24 h | holders must leave |
| 7 | a sale or farming of a new coin paid in BNB (Launchpad, Launchpool): the notice | long BNB 24 h | BNB must be held to take part |
| 8 | Binance will support a coin's upgrade, fork, swap or airdrop: the notice | long 72 h | "buy the rumour"; holding gives the right |
| 9 | opening on Coinbase of a coin already on Binance | short from 1 h after, 72 h | the run came before |
| 10 | opening on Upbit (won) of a coin already on Binance | short from 1 h after, 24 h | Korean rush, then return |
| 11 | central bank's scheduled decision | long the 24 h before, out 15 minutes before | the drift known on stocks |
| 12 | the same, after | follow the first hour's move, 24 h | news is digested slowly |
| 13 | US inflation | long the 24 h before | as 11 |
| 14 | US inflation, after | follow the first hour, 24 h | as 12 |
| 15 | US jobs | long the 24 h before | as 11 |
| 16 | US jobs, after | follow the first hour, 24 h | as 12 |
| 17 | monthly options expiry (last Friday, 08:00 UTC) | short the 24 h before | price held down until then |
| 18 | the same, after | long 24 h | released |
| 19 | weekly expiry | short the 24 h before | as 17 |
| 20 | weekly expiry, after | long 24 h | as 18 |

The scheduled dates (11 to 20) are measured on the 25 research coins together, equal money, those open on the day.
**20 variants: bar t 2.9.** Everything else in the tables (other lengths, the opposite way, the other entry) is shown to understand. If one of those cells is taken up, all the cells count: about 20 kinds x 4 lengths x 2 entries x 2 ways = 320, bar t 3.9.

**Known in advance to be weak:** a market that rose most of 2020 and 2021 pays every long (hence the measure less BTC and the random dates); shorting these coins was often impossible to 2021; Kraken Futures lists some 300 coins today, not each of these.

## Second rule, written after the first tables, before its own result (2026-12-24, committed 00:12 Paris): could it be sold short?
The first tables sell coins short at spot prices, as if anyone could. Most could not be sold short. So the short bets 2, 4, 6, 10 are made again **only on coins whose dollar perpetual was already
trading on Binance at the time of entry (for one hour at least), at the perpetual's own prices, with the funding it paid** (Binance futures archive). Same entry, same length, same costs.
This version is the one that counts for money; the spot version only says whether the effect exists. 4 more variants (24 in all, bar t 2.9 for up to 30). Under 20 cases: said, not judged.

## Results to 2021 (2026-12-24, 00:19 Paris). Variants counted: 25 (20 written, the 4 "could it be sold short", and bet 2 on coins with no earlier price), bar t 2.9
2,326 listing and 458 delisting notices, 4,575 news, 685 others, each with its publication time. Gains in bps of the bet, before the 19 bps of an entry and exit; t after costs, one day = one case.

| # | Bet | Cases (days) | Gain | t | Right, of 100 | Reading |
|---|---|---|---|---|---|---|
| 1 | listing notice, long 4 h | 88 (83) | +445 | 1.05 | 47 | the price is up 25 % on average within the first minute; nothing sure after |
| 2 | open on Binance, short 72 h | 88 (83) | +1,127 | 4.38 | 75 | real on spot; **0 of 88 had a perpetual to sell an hour after opening** |
| 2b | the same, no earlier price elsewhere | 192 (171) | +724 | 1.55 | 74 | 0 of 194 with a perpetual |
| 3 | futures notice, long 4 h | 77 (60) | +128 | 0.96 | 53 | nothing |
| 4 | futures, a day after, short 72 h | 76 (59) | +578 | 1.59 | 71 | on its perpetual: 33 cases, +681, t 1.36, one lost 81 % |
| 5 | margin opened, long 4 h | 333 (115) | +35 | 0.98 | 48 | nothing |
| 6 | delisting notice, short 24 h | 31 (13) | +2,905 | 9.86 | 100 | real on spot: -1.5 % after 2 minutes, -25 % after an hour (middle case); **0 of 36 with a perpetual** |
| 7 | sale paid in BNB, long BNB 24 h | 49 (49) | +243 | 2.15 | 67 | under the bar; less BTC's move t 0.96 |
| 8 | support of an upgrade, long 72 h | 228 (171) | -259 | -2.15 | 39 | the opposite of what was written |
| 9 | open on Coinbase, short 72 h | 74 (43) | -270 | -0.48 | 62 | nothing |
| 10 | open on Upbit, short 24 h | 29 (26) | +605 | 3.09 | 90 | with a perpetual: **11 cases, too few to judge** (+434, t 2.06) |
| 11, 12 | central bank: 24 h before; follow 24 h | 32; 35 | +109; -29 | 1.16; -0.50 | 72; 46 | nothing |
| 13, 14 | inflation: the same | 50; 50 | +80; -26 | 0.89; -0.44 | 58; 44 | nothing |
| 15, 16 | jobs: the same | 49; 49 | -32; +46 | -0.75; 0.37 | 57; 47 | nothing |
| 17, 18 | monthly expiry: short 24 h before; long 24 h after | 50; 49 | -17; +140 | -0.52; 1.86 | 48; 82 | under the bar |
| 19 | weekly expiry, short 24 h before | 215 | +39 | 0.52 | 46 | nothing |
| **20** | **weekly expiry, long 24 h after** (Friday 08:00 to Saturday 08:00 UTC) | 215 | +153 | 4.15 | 73 | **passes; see below** |

**Bet 20 on the judge** (`judge_calendar.py`: 25 coins, Kraken, funding, 2016 to 2021): Sharpe 1.52, t 3.72; an hour late 1.26, t 3.09; 2018 to 2021: 2.20, 2.96, 2.02, 1.06; +97 bps a trade after costs, right 61 of 100;
worst fall 41 %; correlation with the bot 0.12, a quarter of the risk in it 2.65 to 2.88. It passes (a), (b) and (c).

**What speaks against bet 20** (`friday_checks.py`), and it is serious:
- These years rose: any other day gave +35 bps against Friday's +98 (2016 to 2021). About a third of the gain is only being in a rising market.
- Days shuffled inside each week, 2,000 times: some day of the week looks as good as Friday in **200 of 2,000**. The bet was written before, not picked among 7 days, but this is no proof.
- The reason written (options expiry) is not supported: monthly expiries, much larger, give +101, the other Fridays +97. It may be a Friday, not an expiry.
- It weakens: 2020 and 2021 about +100 bps, 2018 and 2019 about +155.
For it: 14 of 17 coins have a gain with t 1 or more, the middle week is +89, and without its 10 best weeks it still gives +52.

**Two faults of mine, fixed before these figures were kept.** A download failure was read as "this coin did not trade"; now only the archive's own "not found" is (all empty files asked again: the same 156 are really absent). A run
stopped midway left a broken file; files are now written whole or not at all. The perpetuals were fetched again from zero; the 11 main bets on notices, run again, are the same but bet 9 (-262 to -270 bps), whose one-minute prices were missing.

**Not looked at:** scheduled supply releases (no clean free history, its card), venue maintenance and our venue's network notices, the surprise in a published figure (only the price's own first hour), Binance notices of the "news" kind other than support,
KuCoin's notices, notices dated by their text's planned hour, coins that Gate.io did not have. Upbit's list holds only coins it still trades; its notices refuse this host (403) and were left alone.


## Third rule, written before its result (committed with its code): our venue's notices
Kraken's scheduled notices on our coins, dated by their `created_at` (`runs/night_20261218/data_mechanism/kraken_events.json`): 49 to 2021, of which 7 on a network's upgrade (under 20: shown, not judged).
**Bet 21, one variant (26 in all, bar t 2.9):** maintenance of a coin's deposits and withdrawals: long the coin 24 h from one minute after the notice, because coins cannot be brought in to be sold. Prices of Binance spot, as above.
Expected: little, since the coin can be sold everywhere else. The planned hour is not used: it is often a later revision.

Bet 21: nothing (38 cases, +218 bps, t 1.40; middle case +21).

## Fourth rule, written before its result: does the Friday bet stand on its own? (BRIEFS.md rules 11, 16, 17; no new variant, none of these may replace it)
The bet unchanged, to 2021: (1) again on the corrected judge (the gains a trade printed before were up to 9.5 bps too high; Sharpe and t were right); (2) neighbours: held 16 and 32 h, started 4 h earlier and later; at double cost;
(3) **on the 25 coins most traded at the time**, dead ones in, ours included: it goes on only if its Sharpe there is 0.5 or more and it still earns an hour late. Expected: it stands, lower.
(4) The same coins held all week, and held all week except on Friday's 24 hours: what Friday adds to being in the market. Shown.

**Result.** (1) The judge after its correction: Sharpe 1.52, t 3.72 as before; after costs +97 bps a trade (+106 in my first message); **an hour late 1.26, t 3.09, +87 bps**; double cost 1.20. (The late figure was printed 1.30, then 1.12, before
`fast.py` stopped charging a late trade for a missing hour; 1.26 is the one of its version 5d9f8ee6b56.)
Won 58 of 100 after costs, average win 1.17 losses. Distance to 2 % a day: alone 0.054 % a day at a 20 % worst fall (2.7 % of the way). To come closer: it is one bet a week on coins that move together, so more coins would hardly help.
(2) Neighbours, Sharpe: 16 h 1.26, 32 h 1.79, 4 h earlier 1.37, 4 h later 1.34; at double cost 0.89 to 1.51: all work.
(3) The 25 most traded at the time, from 2017-12: **1.82** (t 3.68), an hour late 1.81, double cost 1.51; 2018 to 2021: 2.06, 2.98, 1.91, 0.68. The coins that are not ours: 1.54.
(4) Our coins from 2017-12: Friday's 24 h 2.15; all week 0.90; all week without them 0.00.
**What this does not answer:** these other coins moved on the same Fridays as ours, so they are no second proof against luck; the 200 shuffles in 2,000 stand.
**Decision of the study session (2026-12-24):** no reading from 2022, not a candidate; the direction keeps its reading; offered to direction 2 as a signal.

## Fifth rule, written before any price after 2021 (2026-12-24): the short bets where a perpetual exists, 2022 to 2024
The study session said yes to rule 6 for these bets: **2022-01-01 to 2024-12-31 choose; 2025-01-01 to 2026-08-31 is read once, after its yes.** Known before writing: titles and dates only (20 delisting notices, 73 coins in listing notices).
**The bets, unchanged:** A. delisting notice, short 24 h. B. coin newly open on Binance and already traded elsewhere (a Gate.io price a day before its notice), short from 1 h after the opening, 72 h. C. opening on Upbit of a coin on Binance
for 7 days, short from 1 h after, 24 h. 3 variants. Beside, not judged: B on coins without a price elsewhere.
**Taken:** every coin whose Binance dollar perpetual had been trading for an hour at entry (A: at the notice). One that closes before the exit is KEPT, out at the average of its last hour of trades (how Binance settles), and counted.
**Price:** the average price (value over volume) of the first whole minute starting at least 60 seconds after the event (B, C: 60 minutes later); the exit the same way. Beside: 5 and 15 minutes later than that event; one hour late.
**Paid:** 20 bps each way, 40 beside; every funding payment between entry and exit, on its own line.
**Bar:** t at least 2.5 on days of notice (cases of one day averaged) after 20 bps a side and funding; still earning an hour late; a gain in at least 2 of the 3 years. Judged only with 20 cases and 10 days or more.
**Shown:** the worst case, the worst rise during a bet, the loss it makes with a tenth of the account; on how many cases Kraken Futures had the coin at the time; how fast we would see a notice (`watch_notices.py`).
**Expected:** A keeps a gain but most of it is gone within minutes, faster each year, and funding takes part of it; B weaker than on spot to 2021; C too few cases.

### Added before any result of the fifth rule was read (2026-12-24): counts show A and B will be too few
Counted from dates alone: a perpetual was open an hour before entry in 13 cases of A (8 days of notice) and 9 of B (6 with a price elsewhere). Most perpetuals of B opened with the spot pair or after it. By the rule they will be **shown, not judged**. The rule is not loosened.
The reason of A (holders told that a coin leaves must sell) has two other kinds of notice, where the perpetual exists by nature. Same entry, length, costs, bar and years:
- **D. Binance puts its warning tag ("Monitoring Tag") on a coin**: short 24 h. The tag was created on 2023-07-26, so there is no earlier data. 6 days of notice: expected too few alone.
- **E. Binance announces the end of a coin's dollar perpetual**: short 24 h.
- **F. A, D and E together**, a coin named again within 3 days counted once: **the main one**, since it asks the reason itself with the most cases.
Variants of this rule: 6 (A to F), bar t 2.5 (up to 7). Counted for the whole direction: 26 + 6 = 32.

## Results of the fifth rule (2022 to 2024; `late.py`, `late_speed.py`): nothing passes; 2025 on not read
Gains after 20 bps a side and funding; t by day of notice.
| Bet | Cases (days) | Price | Funding | After costs | t | Won, of 100 | An hour late | Worst case | Kraken had the coin then | Answer |
|---|---|---|---|---|---|---|---|---|---|---|
| A. delisting notice | 13 (8) | +882 | -152 | +690 | 1.13 | 62 | +238 | LOOM -19.5 % | 9 | too few |
| B. new on Binance | 6 (6) | +1,510 | +39 | +1,509 | 0.94 | 67 | +190 (8 cases) | WIF -53 % | 3 | too few |
| C. new on Upbit | 24 (24) | +399 | -95 | +264 | 1.42 | 62 | +316 | ID -19 % | 15 | **fails** |
| D. warning tag | 16 (6) | +236 | -5 | +191 | 1.30 | 44 | +194 | BLZ -10 % | 10 | too few |
| E. perpetual removed | 34 (17) | -357 | -51 | -449 | -1.34 | 50 | -221 | SRM -71 % | 9 | **fails** |
| **F. A, D, E together (the main one)** | 63 (31) | +49 | -60 | **-51** | -0.36 | 51 | -18 | SRM -71 % | - | **fails** |

At 40 bps a side each is 40 bps lower. C holds one case of USDC, a dollar coin the rule let in; without it +277, t 1.43. A coin with a tenth of the account in it cost at worst 7.1 % of the account (SRM). 5 perpetuals of E closed during the bet and are kept, at their last hour.
- **The delisting fall is now gone before we can act.** With a perpetual (2022 to 2024), the middle case has lost 15 % one minute after the notice, 22 % after 24 h. Without one (to 2021) it took an hour to lose 25 %.
- **It can kill:** UNFI, sold on 2024-10-23, traded at 3.9 times the entry price 15 hours later on real volume, then closed the bet at -6.5 %. A stop or a margin call there turns a small loss into a very large one; none is simulated.
- **A perpetual's own end is no reason to sell:** the short loses, and SRM and ANC ended 63 and 54 % higher when they closed.
- Kraken Futures had 9 of A's 13 coins then; today it lists 1 of the 13. "No" can also be "removed since and no longer known".
- C is the only one whose sign holds everywhere (spot to 2021, perpetuals 2022 to 2024, an hour late, on Kraken's coins +405, t 2.08 with 15 cases), but it is under its bar, and Upbit's list holds only coins it still trades.

**How fast would the bot see a notice?** By asking Binance's public list (`watch_notices.py`, every 15 seconds; running, no new notice yet). Upbit's notices refuse this host (403); its openings can be read from its public list of markets.
Even at 15 seconds the first-minute fall of A is mostly taken by others.

**Do scheduled events bring LARGE moves, whichever way?** (`share/scheduled_size.json`, to 2021; rank of the move among comparable days, 50 = nothing special.) Hardly: central bank 57 in the first hour (t 1.5), inflation 50, jobs 49; monthly expiry 62 over 4 hours
(t 3.0, the best of 15 figures, and compared with days that include weekends). My first version compared with the average move and was wrong: lopsided moves put any normal day below the average. Crossing 9 (dated event x size) starts weak.

## State and count
Tables: `judged/` (until 2026-12-24 00:38 Paris they were in `results/`, a folder this repository leaves out of git, so they had not been pushed).
**32 variants** (26 to 2021, 6 on 2022 to 2024). One bet passed its bar (Friday) and was refused as a candidate; no other passes. The direction's reading of 2022 on, and of 2025 on for the late bets, is unused.
| Aspect | Measured | Not measured |
|---|---|---|
| Kind of event | listings, delistings, futures, margin, tags, upgrades, venue notices, central bank, inflation, jobs, expiries | supply releases (no clean free history); the surprise in a figure against what was expected; other exchanges' notices (KuCoin's can be read); court and regulator dates |
| Time of entry | 1, 5, 15 minutes, 1 hour | seconds (others are there first); before a notice (nothing public says it) |
| Way | the one written, the opposite seen in the tables | - |
| Tool | long and short, market orders | a limit order far below or above, waiting for a squeeze like UNFI's (direction 5) |

## Next
1. The poll of the notices page runs until about 20:00 Paris on 2026-12-24: the delay it measures goes here.
2. Upbit openings (C): the one sign that repeats. More cases could come only from other exchanges' openings (KuCoin, Bithumb); each is a new variant, so the bar goes to 3.3.
3. `share/`: every event with its publication time (signals/, common format), the calendar, the size ranks.

**Watch, second gap (2026-12-24):** the watcher was found stopped at 09:13 Paris, moment and cause unknown (the machine restarted at 07:05 Paris), and started again at 09:14. No new notice had been recorded until then.

**Read at 11:32 Paris on 2026-12-24: no case, no delay measured.** From 2026-12-23 23:23 UTC, when the watch began, Binance published nothing in the two lists followed (last ones: 2026-12-22 12:30 and 2026-12-23 08:45 UTC, read from the lists themselves), so the watcher's two stops missed nothing. It goes on until about 03:15 Paris on 2026-12-25, if the machine does.

**Watch ended as planned (03:15 Paris, 2026-12-25): still no case.** In its 28 hours Binance published nothing in the two lists (checked again on the lists at 04:35 Paris). How late the bot would see a notice stays not measured.
