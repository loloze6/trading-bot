# Night of 17-18 December 2026: report, session by session

Written 2026-12-18 about 09:15 Paris, from each branch's record (its "State" paragraph and tables) and the sessions'
messages. Times are Paris time. Nothing was merged into the working branch or master: every change is on its own
branch, for your approval. The journal with every message and decision: `NIGHT_20261218_RUN.md`.

## First, one question for you
**Does the bot trade real money today?** The repository says paper: `live_preparation/06_live.md` (2026-12-08) says
"no real order ever sent", the host runs `v8_20coins_sized` on paper, and the service never passes `--orders on`.
Only `topics/NEXT_STEPS.md` says "first live order 2026-12-09". Sessions E and F found the same mismatch. Which is
true? (It changes which file "the live portfolio" is in several items below.)

## The night in a few lines
- **The main result: a new portfolio rule that earns more per dollar, honestly measured.** On the same 25 coins and
  years, judged only on the past: +59.6 % a year at a 20 % worst fall, against +41.4 % for today's rules. With the
  same money in the market: +57.1 % against +41.4 %. On four coins never used (the new draw), it is slightly better
  but the test cannot tell the two apart. 2026 (8 months) goes against it.
- **The live v8, honestly measured, earns +26.3 % a year at a 20 % fall, not the +68.2 % stored.** The stored figure
  read the years it was judged on.
- **The market layer is rebuilt as you asked** (raw candles of the run's own coins, aggregation in the components,
  no extra fetch live) and proven; one live check is not passed yet.
- **The data mechanism is reviewed** (7 defects, all fixed or designed); three new series built (the price of
  leverage, US yields, Wikipedia views); the free sources mapped.
- **Two defects of shared code found by the runs** (a broken test that made every component build fail in the market
  runs; an engine defect that made a veto read 0 when it compares a series with its own past): both fixed on
  branches.
- **Research runs: 4 resumed runs finished (new real and paying strategies: 4 + 5 + 2), 4 market runs and 3 data
  runs launched**; the market runs found nothing that pays so far; the data runs were held up by the two defects.
- **The usage limit stopped the night twice** (04:37 to 06:40, and from about 08:15). Six runs are stopped mid-way;
  A, B, C and E wrote their state but not their final message. The next reset is about 11:40.

## Timeline
| Paris time | What happened |
|---|---|
| 00:30 | 6 work sessions (A to F, Opus 5.5 high) and 4 resumed runs launched, each on its own branch |
| 01:28-01:37 | the usage limit stops 6 sessions; resumed at 01:46 |
| 02:42 | session B proven: the first two market runs launched |
| 03:47 | the two other market runs launched |
| 04:32 | session C's branch proven: the three data runs launched |
| 04:37-06:40 | **the usage limit stops every session** (two hours lost); all resumed at 06:50, final messages moved to 09:00 |
| 07:00-08:10 | the runs find two defects; fixed and taken into the runs |
| about 08:15-08:30 | **the usage limit stops the sessions again** |

## Money (research runs only; the work sessions are not counted in USD by the workflow)
| Run | USD | State |
|---|---|---|
| average trade size (resumed) | 27.30 in total (+20.61 tonight) | finished |
| statistical model (resumed) | 42.37 (+20.11) | finished |
| v8 direction (resumed) | 48.68 (+20.68) | finished |
| fast 4 hours (resumed) | 38.65 (+20.28) | finished |
| strong and weak coins | 20.54 | finished |
| market trend, coins moving together, leaders and laggards | about 8.5, 3, not reported | stopped by the limit |
| funding (corrected feed), lending rate, US yields | 5.10 for the lending rate; the others not reported | stopped by the limit |
| **known so far** | **about 120 tonight** | budget given: 220 (the 15 USD more for the trade-size run were refused by its own session's guard, rightly: its task had not named them) |

---

## Session A: the portfolio rule
**Your objective (verbatim):** ""keep the largest set of really different bets" ok if we define properly and cleany
the terms "set" and "bets" meaning busines definition and card." and "ok but we still need to compare the versions of
portfolio on same coin and window to take only the variable "rule of creation". Still ok to test it also on new draw
as well. Ok for change." and, on two figures per version, "you suggestion sounds ok".

**What it did**
1. Wrote the definitions card (`common/distinct_bets.md`): a bet, the same bet, a set of distinct bets, the largest
   set, a share of the portfolio's risk.
2. Made the honest judge a standard tool (`orchestration/portfolio_rule_judge/`): each year judged only with what was
   known before it. It gives the night before's numbers exactly.
3. Wrote the rules as versions in `combine`: today's rules rebuild v24 exactly; the new rule ("distinct bets") is
   another version.
4. Compared the two on the same 197 strategies, 25 coins and windows; only the rule changes.
5. Ran the final test on the new draw (four coins never used).
6. Answered my three questions (below) and built a third version with the 17 strategies the night produced.

**What it found**
| | Today's rules | New rule |
|---|---|---|
| Honest, same coins and windows, at a 20 % worst fall | +41.4 % a year (Sharpe 1.56) | **+59.6 % (Sharpe 2.02)**, better in 17 of 24 windows |
| 2018-21 / 2022-25 / 2026 | +76.2 / +24.3 / **+2.0** | +105.9 / +41.0 / **-6.3** |
| Same money in the market (41 % of capital on average) | +41.4 % | +57.1 %; return per dollar 1.39 against 1.00 |
| At most 100 % of capital in the market every day | +22.6 % | +28.1 % |
| Final test, four new coins (ICP, CVX, QNT, MANA, 2021-2026) | +8.3 % (Sharpe 0.64; holding the coins 0.69) | +12.4 % (Sharpe 0.70); 10 of 17 windows: cannot tell them apart |
| Each part of the new rule alone (admission / largest set / equal risk) | | +42.4 / +24.3 / +42.5 %: only the three together carry |
| With the night's 17 extra strategies | +39.0 % (takes none of them) | +70.5 % (takes 3) — not out of sample, see below |

- **Two figures per version:** v8 (live) +26.3 % honest against +68.2 % stored; v9 to v17 about +26 to +27 %; v18
  to v24 +34 to +41 %.
- **Why 2026 goes against the new rule:** not which strategies it admits, but the equal-risk weights: they put more
  on a few strategies that lost in 2026 (15 losers; the worst 3 are 53 % of the loss). In 2022-25 the same mechanism
  made the gain.
- **Why the four new coins earn so little under both rules:** mostly the coins themselves (simply holding them did as
  well); 10 to 19 points come from the dates.
- **The scale:** the new rule's scale (x7.8 against x2.9) looked like more leverage. It is not: the money actually in
  the market is the same (41 % against 43 % of capital on average). The x7.8 is only how the weights add up.
- **With the night's strategies:** today's rules take none of the 17 (they do not pay alone). The new rule takes
  three, including one that reduces v8's loss. The +70.5 % is not a clean figure: the direction run chose its
  strategies by reading every year, 2026 included.

**Decisions taken for you:** none beyond the plan. I asked the three extra questions (2026, the coins' gap, the
scale) because a practitioner would ask them before approving.

**Other infos:** the session's warnings, in front of every table: about 90 rule variants were tried on these years
the night before, so the luck figures understate chance; the final draw is 4 coins over 2021-2026, weak evidence.
Its final message was not sent (the limit); its State says done. Branch `night20261218-portfolio-rule` (`f73c1ef5cab`).

## Session B: the market layer reworked
**Your objective (verbatim):** "I would have prefer the component to have raw data of the market (coin in used in the
backtest/live traded list of coin) - at least the close / volume for each coin, even better of all ohlcv. And then make
the aggregation into the component itself." and "we do not need watched paper run - look at live trading steps we did
for current bot version (baxktest on server, mock, etc..) we just need to do the same".

**What it did**
1. Carried the run's coin list to the engine (it runs one coin at a time).
2. Gave a strategy the whole candles of the other coins of its own list, as one feed family; the old pre-aggregated
   market feeds removed.
3. Rebuilt the three old market components on the raw candles and added two (coins moving together, behind the
   leaders).
4. Live: the other coins come from the candles the bot already fetches; no other request.
5. Fixed four defects session C found (D1, D3, D4, D7) as separate items.
6. Built the speed fix session E measured: the engine asked git for the commit once per window, 78 % of a daily
   window's time; now once per process.
7. Ran your live steps: backtest mode, mock on Kraken's own candles.

**What it found**
- Same files for v8 (48 of 48); the old values reproduced from the raw candles (108,925 of 108,925 hourly); no
  extra coin fetched live; the speed fix: a daily window 6.5 s to 1.2 s, files identical.
- Live steps: mock on 30 days of Kraken's candles: every decision replayed identically (204 of 204), Kraken asked
  only for the 12 traded coins. Backtest mode: 191 of 204; the 13 others are all on ZEC (the engine counts one more
  last bar), and plain v8 does the same on the old code.
- **Not passed:** one mock check (P3: the account's return against the records, before costs) fails with an hourly
  strategy reading the other coins; the same strategy on its own price passes. Cause not found.
- **Its own error:** it said the branch was proven without rerunning the whole bot suite after the last fixes; one
  older test was broken, and every component build in the market runs failed on it. Fixed, and the runs took the fix.
- Known gaps for you: "the leaders' own move" has no component yet; a warm-up limit in the engine's score mode (an
  older limit, not the new layer).

**Decisions taken for you:** the market runs took B's test fix, and the components wrongly refused because of it were
re-opened (one journal line each).

**Other infos:** B recommends you approve item by item from session C's merged branch (it holds B's work and C's).
Final message not sent (the limit); State written. Branch `night20261218-market-raw` (`96171ceb818`).

## Session C: the data mechanism
**Your objective (verbatim):** "a) see if the bot mechanism is correctly designed to integrate it, manage the
timeframe/frequency/candle buidling and aux data aggregation/strategy update/backtest output integrating it b) see how
live mechanism would integrate it c) list and prioritize each new data individually d)tackle one by one in terms of
source seeking : backtest history finding with data quality check AND how to retrive it live".

**What it did**
1. (a) A review card of how the bot takes extra data (`common/extra_series.md`): 12 points tested on real files, 7
   defects found. It fixed two itself (the funding rule: the last day of every daily window was undercounted), passed
   four to B (fixed), and designed one (a daily series on hourly bars).
2. (b) One live path for every series: each series' live rows come from the same function that wrote its history.
   The time each value is available was measured.
3. (c) A list of 41 series, ordered by one rule written before ranking.
4. (d) Took 26 of them one by one: history, quality, availability live.
5. Built the data side of three series and gave them feeds and components:
   - the price of leverage (Bitfinex's dollar lending rate, from 2016);
   - the US 2-year and 10-year yields;
   - Wikipedia views for 8 coins.
6. Merged its line with B's on one branch and proved it: bot suite 1,959 passed, 0 failed; same files.
7. Diagnosed the lending-rate run's two problems (below).

**What it found**
- The average trade size of Kraken spot does not match the perpetual's. The night before's two trade-size finds are
  strategies on the spot market's crowd: tradable live with one more call per coin.
- Kraken's scheduled events (from its status page): 132 on our coins, all announced ahead (median 10.5 hours), but
  69 rescheduled afterwards and only 14 network events. A candidate, too few events for now.
- **Engine defect (shared code):** a veto that compares a series with its own past (for example "the rate against its
  90-day average") got too little history and read 0 on every bar, with no error. The lending-rate run's two ideas
  were wrongly tested because of it. 2 of 1,068 earlier strategy configurations use such a veto.
- Its own layout fault: a shared value sat between two of its components, and each automatic rebuild deleted it.
  Fixed. Three older components have the same layout; it proposes one rule for the builder.

**Decisions taken for you:** I gave the go to fix the engine defect as its own commit on the session branch (with a
test that fails before), for your approval like every bot change. Asked for proof: same files where no such veto, the
4 configurations before and after, whether either old configuration is in a portfolio. That proof was not finished
before the limit. The Wikipedia run is ready but **not launched**: only 5 of the 12 drawn coins have a file, and the
usage limit was the scarce thing.

**Other infos:** C recommends you approve one branch, `night20261218-data-on-market-raw`, item by item (it replaces
C's and B's branches). Final message not sent; State written at 08:30.

## Session D: free data sources
**Your objective (verbatim):** "For data fetching i heard about cryptohftdata.com api but just fyi, i do not know if it
fits our need. Hotherwise a full web research on what is available for free should be needed."

**What it did:** read and sampled each source, measured against Kraken's own figures, with the rule fixed before
computing.

**What it found**
- **cryptohftdata.com:** free, all 24 of our perpetuals, exact against Kraken on one hour of BTC. But it starts
  2025-06-28 and is hourly files, not live: not a source for choosing strategies.
- **Our market (Kraken's perpetuals) opened 2022-03-22:** no history of our venue before.
- **The rule, tested:** a series from another venue stands in for ours when a trader earns if the venues disagree.
  - It carries: price, funding, basis.
  - It does not: what one venue's crowd does or holds (buy/sell share, positioning, open interest).
- **First free source per kind of data:**
  - Funding: Kraken's own; before it, Binance's archive and Deribit.
  - Flow, open interest, order book: Kraken's own history from 2022.
  - On-chain: Blockchair.
  - Events: Kraken's status page.
  - Implied volatility: Deribit, from 2021.
- **No free, clean source:** token unlocks (DefiLlama costs $300 a month and some of its dates are assumed).

**Decisions taken for you:** I refused the paid DefiLlama.

**Other infos:** for you:
- your Kraken funding export (from 2022-03), to replace Binance's stand-in on the 9 coins where it is poor;
- hosts refused here: Binance's API, BitMEX, Bybit, Reddit, github.com;
- paid options, if wanted: unlocks; order books before 2025.

Final message sent. Branch `night20261218-data-sources`.

## Session E: coins and workflow rules
**Your objective (verbatim):** "add their price file. We took time to fetch them, we store them." and "final coin are
temporary list so we can touch them"; plus the new draw for A's test ("Still ok to test it also on new draw as well").

**What it did**
1. **The new final draw:** ICP, CVX, QNT, MANA (the seed written before the draw). The old final coins and APT,
   JASMY, BAT join the portfolio group.
2. **Stored the price files:** the 18 venue coins and the 7 other coins' hourly files (+170 MB); existing files
   byte-identical.
3. **Three gaps in the workflow's rules, built:**
   - a run's own subject is tested before its discoveries;
   - a component refused for lack of data is asked again when the data code changes;
   - a strategy is retested when its data is corrected (today: 0 of 385,829 windows).
4. **Why v8's 5 reference tests fail:** one of its strategies was rerun on 12-15 with the RSI fix; today's record is
   right, and the live file follows the old one. Option A is prepared as new files: re-measure the live file (size
   0.9357 to 0.9222).
5. **Why line 7.d skipped one idea:** working as written.
6. **The 10 common records session A lacked:** made, with B's speed fix. A record now takes about 4 minutes instead
   of 30 to 50.

**What it found:**
- The git slowness: 1.67 M of the repository's 1.75 M tracked files are backtest window folders. This makes every git
  call slow (5 s a window before the fix).
- Its container was taken back twice while idle with only background jobs: long jobs must run as tracked tasks.

**Decisions taken for you:** E's session refused to overwrite the live portfolio file (right); option A is only a
proposal.

**Other infos:** all seven tasks done; final message not sent (the limit); State written. Branch
`night20261218-coins-rules` (`a675b6f70dc`).

## Session F: the clean-up
**Your objective (verbatim):** "one last idea of session : cleaning restructuring, standardization of the code.
Knowing we made several improvments this week, might be good to step back on what xas documented and ensure it only
reflect the as-is features. Plus checking and moving folder and code in a structured way. Ensuring the naming/convention/cards
are clean. I let you also launch this if you consider it worth it".

**What it did:**
1. Made 72 documents true of today's code (no code changed).
2. Removed the 12 replaced reasoning folders, keeping their run records.
3. Moved the need's tests beside it.
4. Wrote topic 76: the backtest's per-window files are 96 % of the repository's files.
5. An independent reviewer found 14 errors in its own changes; all fixed. Cards' tests: 531 passed, the same 5 known
   failures.

**What it found:**
- Two faults of the reasoning layer, fixed on the working branch the same night: the direction's command did not pass
  the need; the judge silently read v8 when a portfolio file was missing.
- 15 other faults, listed and not touched.

**Not done (waits for the night's merges):** about 45 sentences in the cards the other branches change; the renames.

**For you:**
1. Its CLAUDE.md proposal.
2. The live question above.
3. "The judge" names three different things: which words?
4. `trading_principles.md` is read by no step: keep it unread, or wire it in?
5. The 15 faults.

Branch `night20261218-clean-up` (`f9c10660404`).

## The research runs
**Your words:** "ok we can do it - we have a world of new brief to test here" and "After market rework, new research
session could be run as well, no ?"

| Run | Ideas | Real and paying | Reading |
|---|---|---|---|
| average trade size (resumed) | 20 | **2 distinct** (a burst of crowd buying on a rise keeps rising) | they read Kraken spot's crowd (session C) |
| statistical model (resumed) | 30 | **5, one family** (buy a one-day fall in a choppy or rising market) | |
| v8 direction (resumed) | 36 | 0 pay alone; **7 real and reduce v8's loss in both windows: 4 distinct effects, 3 confirmed on the 25 coins** | the reasoning layer's direction works; today's rules refuse them, the new rule takes one |
| fast 4 hours (resumed) | 26 | **4, likely one family** (buy a heavy-volume breakout or up bar, hold 12-24 h) | similarity check not run |
| strong and weak coins | 19 | 0 (1 confirmed: on a crash day the laggard bounces next day, does not pay) | the new market layer works end to end |
| market trend, coins moving together, leaders | in progress | none so far | held up by the broken test until 07:00; "the leaders' own move" missing |
| lending rate | 2 (wrongly tested) | none yet | the engine defect; being retested under a new run name |
| funding (corrected feed), US yields | in progress | not reported | took the engine fix at 08:10 |

- The unseen-dates test did not run in any of these runs. That is by design in this data use: its dates lie inside
  the research windows.

## For your approval (nothing is merged)
| # | Item | Branch | My recommendation |
|---|---|---|---|
| 1 | The new portfolio rule ("distinct bets") as the rule in force | A | **Adopt it for building the next version**: it earns more per dollar on the same coins and years (+57 % against +41 % at the same money, 17 of 24 windows). Keep v8 live until that version passes its own final test on a fresh draw: the four-coin draw could not tell, and 2026 is against it |
| 2 | Two honest figures beside every version, the judge after each build; the final test of several versions at once, with its resume | A | yes |
| 3 | The market layer (backtest, live, research rules, 5 components) and D1/D3/D4/D7 | C's merged branch | yes for research now; live only after P3 is explained |
| 4 | The commit-mark speed fix (one commit) | B | yes, first (every run is 2 to 4 times faster) |
| 5 | The data review's fixes (funding rule), the three new series, the live design | C's merged branch | yes |
| 6 | The engine fix: a veto's comparisons get their history | C's merged branch | yes, once its proof is finished (after the reset) |
| 7 | The builder rule: a rebuild stops at the class's end (the layout trap) | C's proposal | yes (one rule) |
| 8 | The new final draw; the price files (+170 MB) | E | yes |
| 9 | The three workflow rules (subject first; data limits asked again; corrected data retested) | E | yes |
| 10 | v8's reference: option A (re-measure the live file) or B (rewrite the 5 tests) | E | A, once you confirm which file the host runs |
| 11 | Stop tracking the backtest's per-window files in git (keep each record's summaries) | E, F (topic 76) | yes: it is why git is slow |
| 12 | The clean-up branch, and its CLAUDE.md proposal | F | the branch yes; the CLAUDE.md lines one by one |
| 13 | The words for "the judge" (three things) | F | your call |
| 14 | Your Kraken funding export (2022-03 on) | D | yes if you have it |
| 15 | The Wikipedia run (20 USD, 5 coins only) | C | later: narrow |
| 16 | Resume the six runs the limit stopped, after 11:40 (within their given budgets) | runs | yes |
