# Direction 10, exits: win big and lose small (started 2026-12-24, 00:05 Paris)
Question: the same entry can win or lose by its exit: which exits pay, measured for themselves? Everything stops at 2021-12-31; nothing from 2022 was read.

## State (2026-12-24, 00:41 Paris)
**No candidate.** No exit improves the bot nor 720 other ideas, stops hurt them, and the Turtle rule does not reach its bar. Buying where stops sell passes the bar on our 25 coins but fails its check on 178 other coins.

| Script | What | Result |
|---|---|---|
| `minutes.py`, `sim.py` | one-minute candles of Binance spot, 20 coins; follows an exit minute by minute | tests pass: agrees with `fast.py` (correlation 0.997); 13 exits on random entries earn nothing |
| `bot_exits.py` | the bot's own trades, 11 exit rules | none passes |
| `turtle.py` | the Turtle rule, 4 scales, 2 forms | none passes; 4 h is the closest |
| `after_a_stop.py` | what the price does after a stop | after a fall it comes back within hours |
| `buy_the_stops.py` | buying there, 8 variants | 3 pass t 3.3 |
| `robust.py` | the checks of those | fails on other coins |
| `all_ideas.py` | the 11 exits on 720 ideas tried, 149 of them not confirmed | none helps; no idea failed only by its exit |
| `when_to_enter.py` | crossing 5: wait for the fast return before entering or leaving, 4 variants | none passes |
| `check_waiting.py` | direction 5's candidate in another simulator; crash days and a cap | it agrees; a cap works only if it acts before the fill |
| `beside.py` | what buying after a fall adds beside the bot | a little at 4 h, nothing at 24 h |

**Variants: 27 strategies (11 + 8 + 8), 24 cells looked at to pick the last 8, 12 on the other ideas, 4 on when to enter: 67, bar t 3.3** (2.9 for the first 19). The 16 neighbours of `robust.py` replace nothing and are not counted.

## 1. The bot's own exits are better than the 11 tried (`bot_exits.json`, `profile.json`)
Our strategies have no stop, target or trail: a trade ends when its signal does. Rebuilt on minutes, 2018-09 to 2021 (correlation 0.975 with the replay):
| Exit | Sharpe | t of the difference (asked 2.9) |
|---|---|---|
| as they are | 2.84 | |
| stop 1 ATR (one usual daily range) / 2 ATR | 2.21 / 2.41 | -2.2 / -1.9 |
| trail 2 / 3 ATR | 2.24 / 2.38 | -2.1 / -2.3 |
| stop to the entry price after +1 ATR / after +1 % | 2.68 / 1.53 | -1.3 / **-3.6** |
| target 2 ATR | 2.85 | 0.05 |
| losers out after 24 h | 2.83 | -0.1 |
| every trade 24 h longer | 2.52 | -1.3 |
| winners run / with a stop of 1 ATR | 1.97 / 1.51 | -2.7 / -3.1 |

- After our exits the price does nothing more in our favour (daily trades: -0.07 % at 24 h, t -0.3): they end at about the right time.
- **Topic 48's one helpful rule (stop to the entry once +1 % is reached) was made by its assumed fills.** Followed on minutes it takes the gain a trade from 98 to 26 bps.
- These strategies were confirmed on all years WITH these exits, which favours them. Section 5 removes that doubt.

## 2. The Turtle rule (`turtle.json`)
| One unit | Sharpe | t (asked 2.9) | Won, of 100 | Win / loss | One bar late | Beside the bot (2.65) |
|---|---|---|---|---|---|---|
| 1 day | 1.26 | 2.56 | 35 | 3.6 | 1.29 | 2.61 |
| 4 hours | 1.25 | 2.54 | 32 | 2.5 | 1.40 | 2.62 |
| 1 hour | 0.46 | 0.94 | 28 | 2.2 | 0.59 | 2.47 |
| 15 minutes | -3.49 | -7.1 | 24 | 2.3 | -2.79 | 1.33 |

Above 0 in every year at 4 h and 1 d, but the longs make it (these years rose), and it adds nothing beside the bot. Four units, as written, do worse at every scale.

## 3. After a stop, the price comes back (`after_a_stop.json`)
Random entries, chosen by nothing; the move from one minute after the stop:
| | 1 h | 4 h | 24 h |
|---|---|---|---|
| fallen 1 ATR under the entry | +74 bps (t 4.7) | +94 | +156 |
| fallen 2 ATR | +190 (t 3.8) | +288 | +444 |
| risen 1 / 2 ATR over the entry | -1 / +38 | +13 / +64 | -142 / -167 (it goes on) |

Mostly 2020 and 2021. A stop on a long sells just before the rebound. On other rules too, a stop filled an hour late did better than on time.

## 4. Buying there (`buy_the_stops.json`, `robust.json`, `robust_more.json`)
Buy at the first hourly close 2 ATR under the highest price of 24 hours, sell after 24 h or 4 h. To 2021, after costs:
| | 24 h, Kraken | 24 h, Binance | 4 h, Kraken | 4 h, Binance | 24 h, 178 other coins | 4 h, 178 other coins |
|---|---|---|---|---|---|---|
| t | **4.19** | 3.06 | **3.55** | 3.50 | **1.26** (asked 2) | **1.86** (asked 2.5) |
| Sharpe / one hour late | 1.72 / 1.58 | 1.53 / 1.36 | 1.45 / 1.65 | 1.74 / 1.49 | 0.64 / 0.60 | 0.94 / 0.92 |
| gain a trade, bps | 456 | 411 | 188 | 183 | 288 | 156 |
| won, of 100; win / loss | 67; 1.9 | 67; 1.8 | 65; 1.5 | 68; 1.3 | 66; 1.1 | 61; 1.3 |
| trades a day | 0.24 | 0.28 | 0.35 | 0.41 | | |
| beside the bot (2.65) | 2.52 | 2.52 | 2.63 | 3.09 | | |

- The minutes' rule (2 ATR, 4 h) passes too: t 3.54, but one hour late its Sharpe falls from 1.74 to 0.87. 1 ATR: nothing.
- 24 h: 16 of 16 neighbours above 0, 15 with t above 2; double cost 1.65; without its 10 best days t 3.4 (Kraken), 1.5 (Binance); with a quantity bought once (`fast.py` keeps the size constant for free) t 4.07.
- **Why it is not a candidate:** our 25 coins are those alive in 2026, which flatters buying falls. On the 178 other pairs, dead ones included, it earns but is not sure: every coin falls the same day, so
  1,015 trades are 226 days, and 12 March 2020 alone, 50 purchases, costs 32 % of the money. It hardly adds beside the bot, which already buys falls.
- Beside the bot, each side scaled once by its whole swing (`beside.json`; known only afterwards, a description): 4 h takes 2.95 to 3.11 on Kraken (t 1.0) and 3.31 on Binance (t 2.1); 24 h adds
  nothing (2.92, 2.98). `fast.py`'s own measure is lower because it scales a rarely trading rule up just before a fall.
- It is a cousin of direction 3's general panic (t 3.3 there), found by another road.

## 5. Did some ideas fail only by their exit? No (`all_ideas.json`)
Every record that kept its positions (748 ideas; 1,458 older records kept none), to 2021. "Not confirmed" = 149 ideas step 5 did not confirm:
| Exit | Not confirmed: better, of 100 | t of the pooled difference | Confirmed (571): better | t |
|---|---|---|---|---|
| stop 1 ATR | 25 | -2.9 | 29 | -2.3 |
| trail 2 ATR | 9 | -2.9 | 17 | -3.0 |
| stop to the entry after +1 % | 9 | -3.3 | 16 | -4.6 |
| target 2 ATR | 9 | -2.7 | 27 | -2.7 |
| losers out after 24 h | 32 | -2.4 | 32 | -2.9 |
| 24 h more | 58 | 0.4 | 48 | -1.4 |
| winners run | 62 | 0.0 | 50 | -0.9 |

- Every exit that cuts a trade lowers these ideas too, the not-confirmed ones included; the ones that lengthen it change nothing. Our exits do not win because the strategies were chosen with them.
- The best exit of each idea to 2019, used in 2020 and 2021: worse than no change (t -2.0 not confirmed, -1.4 confirmed). Choosing an exit on the past does not work.

**The average idea, failures included** (asked by the study session; nothing is picked). Average change of the Sharpe, and of the gain a year in points of the account:
| Exit | 149 not confirmed | 571 confirmed |
|---|---|---|
| stop 1 ATR / 2 ATR | -0.24, -7.2 / -0.13, -3.6 | -0.19, -5.6 / -0.12, -3.4 |
| trail 2 / 3 ATR | -0.53, -14.1 / -0.30, -9.7 | -0.30, -9.3 / -0.20, -6.9 |
| to the entry after 1 ATR / 1 % | -0.23, -7.7 / -0.51, -15.5 | -0.09, -3.9 / -0.46, -12.1 |
| target 2 ATR | -0.56, -15.0 | -0.22, -8.1 |
| losers out after 24 h | -0.15, -7.4 | -0.11, -5.1 |
| 24 h more / winners run | +0.01, +1.3 / -0.01, +0.8 | -0.05, +0.5 / -0.04, +1.4 |
| stop 1 ATR and winners run | -0.24, -6.6 | -0.19, -4.1 |

No exit raises the average failed idea: nothing for the research workflow. The last two add a little gain only by holding more money at work; the Sharpe does not move. **Records that allow it: 748 distinct ideas,
720 with 100 days or more in a position, of 2,226 records** (1,458 kept no positions).

## 6. When to enter: waiting for the fast return does not help (crossing 5, `when_to_enter.json`)
Moves under 4 hours partly come back, so: if the price has just run our way by 1 usual move or more, wait.
| Rule | Sharpe (2.84 as they are) | t of the difference (asked 3.3) | t with every fill an hour late | A day at a 20 % worst fall |
|---|---|---|---|---|
| enter 4 h later | 2.82 | -0.4 | -1.4 | 0.249 % |
| enter 1 h later | 2.87 | 0.8 | -0.4 | 0.252 % |
| leave 4 h later after a move against us | 2.89 | 0.9 | 0.6 | 0.265 % |
| enter and leave 4 h later | 2.86 | 0.2 | -0.6 | 0.270 % |

Why: after a run our way the price does not come back on OUR entries, it stands still (0 bps in 1 h, +12 in 4 h, +113 in 24 h): waiting saves nothing. The entries made after a move AGAINST us are the best
ones (+37 bps in 4 h, t 2.8; +129 in 24 h, t 4.1), and they already enter at once.

**Distance to 2 % a day:** as they are, this rebuilt book gives 0.245 % a day at a 20 % worst fall: 12 % of the way (2018-09 to 2021, the size chosen knowing these days, strategies confirmed on all years:
flattering). No exit nor entry delay moves it by more than 0.03 point. To come closer: more unlinked bets; not better exits.

## 7. Direction 5's candidate, checked with another simulator (`check_waiting.py`, `check_waiting.json`; measures, no variant)
Asked by the study session. The rule (`k4 half`: each hour a purchase waits 4 usual hourly moves under the price) was rebuilt from its description, with my own code and my own copy of the minutes.
**The figures agree** (asked before: t within 0.3, 5 bps a fill, correlation 0.98):
| | t, a tick / 20 bps | Sharpe | One hour late, Sharpe | Fills a day | Right, of 100 | After costs, bps a fill |
|---|---|---|---|---|---|---|
| published | 6.69 / 4.63 | 3.29 / 2.28 | | 2.6 | 76 | +92 |
| here | 6.65 / 4.59 | 3.27 / 2.26 | 2.94 / 1.97 | 2.61 | 75.8 | +91.5 |

The daily series correlate at 0.9999. Largest gaps: 12 and 13 March 2020 (-522 against -509 bps, +405 against +395); their cause was not looked for. This checks the simulator, not the idea: both use Binance's candles.

**The fills come together, and those gain least** (a tick / 20 bps beyond):
| Other coins filled within the hour | Of 100 fills | Days | After costs, bps a fill |
|---|---|---|---|
| none | 15 / 16 | 416 / 396 | +155 / +143 |
| 1 to 4 | 29 / 26 | 285 / 236 | +112 / +88 |
| 5 to 9 | 24 / 25 | 98 / 96 | +63 / +42 |
| 10 or more | 32 / 33 | 59 / 57 | +63 / +36 |

**A cap on the total money at work** (20 bps beyond, the harsher fill; no cap is chosen; the tick's table is in the json). `exact`: nothing passes the cap. `a minute late`: the waiting orders are cancelled in the minute after it is reached.
| Size | Cap | Worst hour % | Worst day % | Worst fall % | A year % | Sharpe | Most at work |
|---|---|---|---|---|---|---|---|
| 1 | none | -11.8 | -12.4 | 12.5 | 15 | 2.29 | 0.67 |
| 5 | none | -59 | -62 | 54 | 82 | 2.29 | 3.33 |
| 5 | 25 %: exact / a minute late | -9 / -16 | -11 / -28 | 11 / 25 | 29 / 46 | 2.77 / 2.27 | 0.25 / 1.25 |
| 5 | 50 % | -17 / -25 | -21 / -30 | 20 / 33 | 43 / 46 | 2.43 / 1.96 | 0.50 / 1.46 |
| 5 | 100 % | -32 / -31 | -42 / -44 | 47 / 50 | 58 / 63 | 1.97 / 1.97 | 1.00 / 1.75 |
| 10 | none | **-118** | **-124** | the account is gone | - | - | 6.67 |
| 10 | 25 % | -10 / -31 | -14 / -44 | 13 / 38 | 43 / 96 | 2.89 / 2.40 | 0.25 / 2.50 |
| 10 | 50 % | -18 / -31 | -23 / -55 | 22 / 45 | 64 / 103 | 2.77 / 2.27 | 0.50 / 2.50 |
| 10 | 100 % | -34 / -50 | -42 / -60 | 37 / 59 | 96 / 97 | 2.43 / 1.96 | 1.00 / 2.92 |

- **What counts is who enforces the cap.** Cancelling a minute later is too late: at size 10 one minute's fills take the money at work to 2.5 times the account under a cap of 25 %. Only a limit that acts
  before the fill (orders placed for no more than the cap in total, or an exchange that refuses the rest) keeps the loss at the `exact` figures.
- At size 1 a cap of 50 % or more changes almost nothing; 25 % costs a little gain and does not lower the worst fall.
- Not in the table: funding, an exchange that closes the account first (at 5 and 10 without a cap it may), the 25 coins most traded at the time, the price our own larger orders would move. The best cells are
  read knowing March 2020 and May 2021: a description, not a choice.

## 8. What does the first minute after the hour cost on Kraken Futures? (`first_minute/`, recorded 2026-12-24 01:00 to 2026-12-25 00:05 Paris)
Costs only: these days are after 2026-08-31, no return and no strategy result is read on them. Rules written before the first hour (`cost.py`) and before the refill recording (`refill_read.py`); the
same-coin comparison was added after 5 hours. 24 full hours, 23 half hours, 25 coins, 0 hole in the record, 0 call failed. By coin: `cost.md`; refill: `refill.md`.

**About 9 bps a side, like the rest of the hour, but for one hour a day: at 22:00 UTC (23:00 Paris in winter, midnight in summer) the books empty for one to two minutes.**

| Bps a side, 250 USD, 20 s after the hour, 5 bps fee in | 23 hours | with 22:00 UTC |
|---|---|---|
| the 25 coins, each hour the same weight | **9.2** | 12.0 |
| calm hours / agitated (last hour at least 1 usual move) | 9.0 / 9.6 | 12.7 / 9.9 |
| a coin's agitated hours against its own calm ones | +0.4 ± 0.2 | |
| very agitated (2 usual moves or more) | 9.4 | 9.4 |
| minute 30, the quiet moment | 9.1 | |

- The split of 22:00 UTC was made after seeing it. The written rule (cost to use = agitated hours only) does not show it, because that hour was calm: read the tables of `cost.md` with this in mind.
- To leave out, over 15: GRT 20.3, ATOM 18.5, XMR 17.2 (its 7 agitated hours; 14.4 over the 23 hours, so on the edge). For 5,000 USD also LDO, ONDO and CRV (17).
- Expected and wrong: agitated hours 10 to 50 % wider; measured, about 4 % for a same coin.
- **Not in the cost: the run of the price**, 6.4 bps in the first 20 s, either way (7.4 in agitated hours). Paid or won according to the signals, not read here.

### The hole at 22:00 UTC
| | 60 s before | 5 s | 20 s | 40 s | 60 s | 120 s |
|---|---|---|---|---|---|---|
| 24 December, live, middle coin of 25 | - | 21.0 | 22.8 | 9.6 | 8.6 | 8.5 |
| 20 days drawn, June to August 2026, middle coin of 7 | 10.0 | 31.5 | 31.3 | 27.5 | 21.9 | 11.2 |

- 24 December: seen by the two recorders separately; 250 USD bought 20 s after the hour cost 1,900 bps on GRT and 475 on ATOM. BTC and ETH hardly move (5.8, 6.0).
- Past days, from Kraken's order history (`holes.py`, rules before): 12 holes on 40 days at 22 UTC, 0 on 40 at 21 UTC, 1 on 40 at other hours. All 12 are the 12 days drawn from 10 June 2026 on.
- That date was seen after, so asked again on 30 days not drawn (`holes_again.py`, rule before: daily if over 9 in 10): **19 of 20 days since 10 June. Daily.** 2 of 10 before: it began in the first days of June
  2026. Earlier the same minute was dearer too, 1.1 to 1.8 times, without a hole.
- **On the live bot's 24 coins** (`hole_width.py`, rules before; the 32 days since 10 June already drawn), average cost a side, bps:

| | 60 s before | 20 s | 60 s | 2 min | 3 min | 4 min | 5 min |
|---|---|---|---|---|---|---|---|
| average of coins and days | 10.3 | 26.3 | 22.2 | 12.2 | 11.7 | 11.1 | 10.9 |
| middle | 8.8 | 21.0 | 16.3 | 9.5 | 9.5 | 9.3 | 9.2 |
| coin-days over 2 x their own usual, of 100 | 0 | 59 | 35 | 3.4 | 2.3 | 1.2 | 1.0 |

- **The wait that is enough by the written rule: 4 minutes** (average within 1 bp, at most 1 day of 32 with the middle coin over 1.5 times). 2 minutes already spare 14 of the 16 bps. Expected 3: wrong. What stays
  dear after 2 minutes is GRT, ATOM, ALGO, INJ, LDO. At 20 s BTC 5.7, ETH 6.7, SOL 12.3, BCH 51.8, GRT 67.9. The price's own move during the wait is not measured.
- Cause: not found. Kraken's status page (May, June 2026) and its developers' change notes show nothing at 22:00 UTC. Binance's books do not empty at that minute (`hole_binance.py`: 0.98 of the usual money, 5 days, 6
  coins): it is Kraken's own, or that of a maker who works there. Hyperliquid not looked at.
- Not looked at: 1 September to 23 December 2026 (days kept, only the operator can open them); what the live bot paid at that hour. Coming evenings recorded live to 2 January (`evening.py`).
- A rebuilt book misses orders nobody touched, so the past figures may be somewhat high; on 24 December the method and the live books agree on AAVE, CRV, DOGE and DOT; the rebuild is higher on FIL (149 against 109) and ATOM (3,280 against 253), and has no figure for GRT.
- **What follows for a strategy: no market order between 22:00 and 22:04 UTC; send it 4 minutes later, or with a limit.** The live bot's orders leave 16 to 28 s after the hour, in the middle of the hole.

### After a large trade, when is the money back?
- 23,638 trades of 1,000 USD or more that ate the best price, 23 coins, 17.6 hours. Extra distance for a 5,000 USD order on that side: 2.8 bps at once, 1.6 after 1 s, 0.5 after 5 s, 0.25 after 10 s, 0 after 20 s.
  **Half back in 2 s, back in 10 to 20 s**, also after trades over 25,000 USD (7 coins). Slower: LDO, BCH, XMR (about 1 bp left at 20 s).
- At the OLD price the money is back in 40 % of cases after 20 s, against 64 % from a random moment: often the price has moved. What cutting an order wins in all is not measured here.
- Not covered: a violent day, a normal working day (24 December is thin).

## Notes
- Funding corrected on 2026-12-24 as in `fast.py`: a short receives nothing where no rate is on file. Sections 1, 2 and 5 were rerun: Sharpe moves by 0.02 at most, no verdict changes. Section 4 is longs only. The first messages to the study session carry the figures before it.
- Not charged: the small trades that keep positions equal (about 0.9 % of the account a year on daily bars, the checker's figure); the same with and without an exit rule, so the differences stand.
- The first version of the random-entry test failed on targets: two listings (CRV, GRT) more than doubled in one minute, and turned downward gave prices below 0. The test was at fault, not the simulator.
- Minutes are Binance's, not Kraken's: spikes differ (19 May 2021).
- Why it can't leak: a line in each script; `test` in `sim.py`, `turtle.py`, `buy_the_stops.py`.

## Step back: what this direction measured
| Aspect | Measured | Answer |
|---|---|---|
| Stops, trails, targets, time limits on our trades | yes | none helps; cutting hurts |
| The same on ideas not chosen for their result | yes, 720 ideas | the same |
| "Win big, lose small" with an entry made for it (Turtle) | yes, 4 scales | wins 2.5 to 3.6 x the losses, right 1 time in 3, t 2.5 to 2.6 at 4 h and 1 day: not proven, and it adds nothing beside the bot |
| The other side of the stop | yes | pays on our coins, not sure on the others |
| Money limited on a day when every coin falls | no | buying falls belongs to direction 8 (`size/falls.py`) |
| When to enter, after a fast run | yes, 4 variants | no gain |
| Exits of fast ideas | no | none has passed yet |

**In one line: for our kind of trade the exit is not where the money is; a stop is an insurance that costs Sharpe, it does not earn.** (Not measured: what a stop saves an account that borrows.)

## For the other directions
| File | Gives | Why it can't leak |
|---|---|---|
| `minutes.py`, `sim.py` | any positions + an exit rule -> gains by day and by trade, on Binance's minutes to 2021 | only levels set in earlier minutes act; its `test` |
| `robust.py fetch`, `others` | hourly candles of 308 pairs ever on Binance to 2021, dead ones included, final coins left out | nothing after 2021-12 fetched |

Next: nothing worth a variant until another direction has a fast idea that passes; then its exits, here.
